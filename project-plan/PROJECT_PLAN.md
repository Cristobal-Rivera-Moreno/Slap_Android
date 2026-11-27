# Slap: Project Plan

> **Owner:** Team Lead / Orchestrator
> **Audience:** Android developers joining the project
> **Source design:** `/Users/cris/Documents/work_space/Slap` (`designs.html`, `DESIGN.md`, `PRODUCT.md`)
> **Status:** Draft v1. Theme, icons and fonts are done. No screens exist yet.

---

## Table of contents

1. [What we are building](#1-what-we-are-building)
2. [How the team works](#2-how-the-team-works)
3. [Step 1: Design analysis and main tasks per screen](#3-step-1-design-analysis-and-main-tasks-per-screen)
4. [Step 2: Subtasks per screen](#4-step-2-subtasks-per-screen)
5. [Step 3: Shared UI](#5-step-3-shared-ui)
6. [Step 4: MVVM or MVI?](#6-step-4-mvvm-or-mvi)
7. [Project structure](#7-project-structure)
8. [Roadmap and dependencies](#8-roadmap-and-dependencies)
9. [Working agreements](#9-working-agreements)
10. [Open decisions](#10-open-decisions)

---

## 1. What we are building

**Slap** is an Android app that recommends nearby places **by mood**. Places appear as *stickers slapped onto a map*.

| Item | Value |
|---|---|
| Stack | Kotlin, Jetpack Compose, Material 3 |
| minSdk / targetSdk | 24 / 37 |
| Theme | Light only (dark theme is an open design decision) |
| Design north star | "The Slap Pole": a street lamp post covered in stickers |

Product principles (from `PRODUCT.md`). Every screen should respect them:

1. **Mood first, category second.**
2. **Close beats complete.** A few great nearby picks beat an endless list.
3. **Every recommendation answers "how far, and why this one?"**

### What already exists in the repo

| Done | Where |
|---|---|
| Colors, type, shapes, motion tokens, `SlapTheme` | `app/src/main/java/com/example/slap/ui/theme/` |
| 22 vector icons, fonts, launcher icon, splash, map style | `app/src/main/res/` |
| `MainActivity` with a "Hello Android" placeholder | `MainActivity.kt` |

| Missing | Notes |
|---|---|
| All screens, navigation, state handling, data layer | This plan |
| **Login screen** | Not in the mockup. See [L. Login](#l-login-new-not-in-the-mockup) |
| Dependencies for navigation, ViewModel, maps, location | See [F-02](#phase-0-foundation) |

---

## 2. How the team works

I act as **Team Lead and Orchestrator**. My job is to keep the work parallel and the code consistent:

- Define the architecture and the **contracts** (state, intents, repository interfaces) *before* anyone builds a screen.
- Assign each track an owner, so people rarely edit the same files.
- Review every PR against this plan and `DESIGN.md`.
- Own integration: navigation wiring, merging, and release readiness.

### Tracks (work lanes)

A "track" is a lane of work. One developer can own one or more tracks.

| Track | Owner role | Owns |
|---|---|---|
| **LEAD** | Team Lead | Architecture, contracts, PR review, integration |
| **A** | Foundation dev | Project setup, navigation, MVI base, data layer, DI |
| **B** | Shared UI dev 1 | Sticker family, buttons, chips, text and icon helpers |
| **C** | Shared UI dev 2 | Sheets, nav bar, list items, switch, dialogs |
| **D** | Login and Me dev | Login, Me, Account menu, session |
| **E** | Map dev | Explore, Mood picker |
| **F** | Content dev | Place detail, Saved, Been |

> Track B and C together build the [Shared UI](#5-step-3-shared-ui). Screen tracks (D, E, F) can start from stubs and swap in the real components as they land.

```mermaid
flowchart LR
    LEAD["LEAD<br/>architecture and review"]
    A["A: Foundation"]
    B["B: Shared UI 1"]
    C["C: Shared UI 2"]
    D["D: Login, Me, Account"]
    E["E: Explore, Mood picker"]
    F["F: Detail, Saved, Been"]

    LEAD --> A
    LEAD --> B
    LEAD --> C
    A --> D
    A --> E
    A --> F
    B -.components.-> D
    B -.components.-> E
    B -.components.-> F
    C -.components.-> D
    C -.components.-> E
    C -.components.-> F
```

---

## 3. Step 1: Design analysis and main tasks per screen

### 3.1 Screens found in the design

The mockup (`designs.html`) shows **7 phone frames**. Two of them are the same Explore screen in different states, so we count **6 real destinations + 1 overlay + 1 new screen**.

| # | Screen | In design? | Type | Main purpose |
|---|---|---|---|---|
| **L** | **Login** | **No (new)** | Full screen | Get the user signed in and into the app |
| 1 | **Explore** | Yes | Bottom-nav destination (home) | Map + mood chips + picks deck |
| 2 | **Place detail** | Yes | Full screen (pushed) | One place: distance, hours, price, why it fits |
| 3 | **Been there** | Yes | Bottom-nav destination | History of stamped places, by week |
| 4 | **Mood picker** | Yes | Modal bottom sheet over Explore | Choose a mood; shows low-availability hint |
| 5 | **Saved for later** | Yes | Bottom-nav destination | Saved places with live open/closed state |
| 6 | **Me** | Yes | Bottom-nav destination | Mood mix + settings + sign out |
| 7 | **Account menu** | Yes | Dialog over Explore (tap avatar) | "Hello, my name is" card + shortcuts + sign out |

Also needed but **not a screen**: the **App shell** (bottom nav bar + navigation graph + splash handoff).

### 3.2 Screen flow

```mermaid
flowchart TD
    Splash(["Splash"]) --> Session{"Signed in?"}
    Session -- No --> Login["L. Login"]
    Session -- Yes --> Shell
    Login -- "success" --> Shell

    subgraph Shell["App shell: bottom navigation"]
        Explore["1. Explore (home)"]
        Saved["5. Saved"]
        Been["3. Been"]
        Me["6. Me"]
    end

    Explore -- "tap mood label or chip" --> MoodPicker["4. Mood picker (sheet)"]
    MoodPicker -- "select mood" --> Explore
    Explore -- "tap avatar" --> Account["7. Account menu (dialog)"]
    Explore -- "tap slap or card" --> Detail["2. Place detail"]
    Saved -- "tap row" --> Detail
    Been -- "tap row" --> Detail
    Detail -- "back" --> Explore
    Account -- "Saved for later" --> Saved
    Account -- "Been there" --> Been
    Account -- "Settings" --> Me
    Account -- "Sign out" --> Login
    Me -- "Sign out" --> Login
```

### 3.3 Main tasks per screen

Each row is one **main task**. The detailed subtasks are in [Step 2](#4-step-2-subtasks-per-screen).

| Screen | Main tasks | Track |
|---|---|---|
| **App shell** | Navigation graph, bottom nav bar, auth gate, back-stack rules | A |
| **L. Login** | Design proposal sign-off, layout, auth flow, error and loading states | D |
| **1. Explore** | Map with you-dot and location FAB, search bar, mood chips, slaps on map, bottom sheet with picks deck, mood change animation | E |
| **4. Mood picker** | Modal sheet, mood rows with counts, low-availability note and reminder action | E |
| **2. Place detail** | Map header, hero slap, fact strip, "why it fits", labels, actions, "next slap" card | F |
| **3. Been** | Header, tabs, week sections, stamped history rows | F |
| **5. Saved** | Header, filter chips, "open now" and "later" groups, closed and closing states, reminders | F |
| **6. Me** | Profile header, mood mix bar, settings rows and switches, sign out | D |
| **7. Account menu** | Dialog, HELLO name tag, counts, navigation shortcuts, sign out | D |

### 3.4 Design rules every screen must follow

These come from `DESIGN.md`. Reviewers will check them in PRs.

| Rule | In practice |
|---|---|
| **One Job Per Ink** | Red = HELLO and BEEN, yellow = selection, blue = you. Never swap them |
| **Stock Carries Text** | Text sits on label stock (`stock`) or a mood band, never directly on the map |
| **Marker Is For Names** | Kalam is for **place names only**. Everything else is Archivo |
| **Condensed Voice** | UI headings are Archivo 900, narrow width, uppercase. Numbers use tabular figures |
| **Three Sizes** | Slap sizes are only Large 156 / Medium 122 / Small 98 dp, based on mood match |
| **Tilt Budget** | Map slaps tilt up to 6°. Anything with a sentence on it stays within 1.5° |
| **No Torn Edges** | Clean rectangles. The only deformation is the **curling corner** (closing soon) |
| **Sticker condition = state** | Fresh = open, curled corner = closing soon, grey + struck-through = closed |
| **Reduced motion** | Peel and slap animation falls back to a 150 ms fade |

---

## 4. Step 2: Subtasks per screen

**Conventions**

- Task ID format: `<screen letter>-<number>`. Example: `E-04`.
- **Size:** S ≤ half a day, M ≈ 1 day, L ≈ 2 days.
- **Needs** lists the tasks that must be done first. `SH-xx` means a [Shared UI](#5-step-3-shared-ui) component.
- The first task of every screen is always **the contract** (`UiState`, `Intent`, `Effect`). Once it is merged, UI and ViewModel work can run in parallel.

### Phase 0: Foundation

**Track A. Must finish first so everyone else can start.**

| ID | Task | Size | Needs |
|---|---|---|---|
| F-01 | Folder structure from [section 7](#7-project-structure) (empty packages with `README`-style placeholders are fine) | S | n/a |
| F-02 | Add dependencies to `libs.versions.toml`: `navigation-compose`, `lifecycle-viewmodel-compose`, `lifecycle-runtime-compose`, `maps-compose`, `play-services-location`, DI library (see [open decisions](#10-open-decisions)), `kotlinx-coroutines-test`, `turbine` | S | n/a |
| F-03 | **MVI base classes**: `MviViewModel<State, Intent, Effect>`, `UiState` marker, helpers to collect state and effects in Compose | M | F-02 |
| F-04 | Domain models: `Mood`, `Place`, `PlaceStatus` (Open, ClosingSoon, Closed), `Visit` (stamp), `UserProfile`, `UserSettings` | S | F-01 |
| F-05 | Repository **interfaces**: `PlacesRepository`, `SavedRepository`, `VisitsRepository`, `UserRepository`, `AuthRepository`, `LocationProvider` | S | F-04 |
| F-06 | **Fake implementations** with the mockup data (Lavapiés, Madrid: Taquería Ña, Bao Bar, etc.). Data source is still undecided, so the UI never depends on a real backend | M | F-05 |
| F-07 | Navigation graph: routes for all screens, type-safe args (`placeId`), bottom-nav destinations with state restore | M | F-02 |
| F-08 | `SlapApp` root composable: `SlapTheme` + `Scaffold` + nav host + auth gate; replace the `Greeting` placeholder in `MainActivity` | M | F-07 |
| F-09 | Mood to ink mapping (`Mood.ink`, `Mood.onInk`) in the theme package | S | F-04 |
| F-10 | Test setup: ViewModel test rule, fake dispatcher, Compose UI test sample, screenshot test decision | S | F-03 |

### L. Login (NEW, not in the mockup)

> The design has no Login screen, but `PRODUCT.md` lists "accounts" as undecided and the Account menu shows an email address plus "Sign out". So the app needs a sign-in entry point. **Subtask L-01 produces a design proposal that the designer must approve before UI work begins.**

**Proposed layout** (matches the sticker language):

```text
┌─────────────────────────┐
│                         │
│      [ wordmark SLAP ]  │   ← existing wordmark_slap drawable
│   what's around?        │
│                         │
│  ┌───────────────────┐  │
│  │ HELLO, MY NAME IS │  │   ← red band (same as Account menu tag)
│  │                   │  │
│  │   ____________    │  │   ← "who are you?" sticker, slight tilt ≤1.5°
│  └───────────────────┘  │
│                         │
│  ( Continue with Google )   primary pill (ink)
│  ( Continue with email  )   outline pill
│                         │
│   Privacy  ·  Terms     │
└─────────────────────────┘
```

| ID | Task | Size | Needs |
|---|---|---|---|
| L-01 | **Design proposal**: sketch or HTML mockup of the Login in `designs.html` style; get designer sign-off; decide sign-in methods | M | n/a |
| L-02 | **Contract**: `LoginState` (Idle, Loading, Error), `LoginIntent` (ContinueWithGoogle, ContinueWithEmail, SubmitEmail, Retry), `LoginEffect` (NavigateToExplore, ShowMessage) | S | F-03 |
| L-03 | `AuthRepository` fake + session storage (signed in flag + `UserProfile`) | M | F-05 |
| L-04 | Layout: wordmark, HELLO name-tag sticker, button stack, legal footer | M | SH-01, SH-03, SH-10, L-01 |
| L-05 | Email entry sheet or step (if approved in L-01): field, validation, keyboard handling | M | L-01, L-02 |
| L-06 | Loading state (button spinner, disabled inputs) and error state (inline message on a note sticker) | S | L-04 |
| L-07 | `LoginViewModel` + unit tests for each intent and effect | M | L-02, L-03 |
| L-08 | Auth gate in `SlapApp`: not signed in goes to Login; signed in skips it; sign out returns here and clears the back stack | S | F-08, L-03 |
| L-09 | Accessibility pass: touch targets ≥ 48 dp, TalkBack labels, focus order | S | L-04 |

**Done when:** a new user can sign in and land on Explore. A returning user skips Login. Sign out always returns here.

### 1. Explore (home)

The most complex screen. It owns the map, the mood chips and the picks deck.

```text
┌─────────────────────────┐
│ ( search ............ ) (CR)   ← topbar: search bar + avatar
│ [HUNGRY][CHILL][WANDER][NIGHT OUT]  ← mood chips
│                         │
│   [slap]    [slap]      │   ← slaps on concrete map
│        (you)        [◎] │   ← you-dot + location FAB
│ ┌─────────────────────┐ │
│ │ HUNGRY, NEARBY      │ │   ← bottom sheet, 40% height
│ │ [pick][pick][pick]→ │ │   ← horizontal deck of 312 dp cards
│ └─────────────────────┘ │
│ Explore Saved Been  Me  │   ← nav bar
└─────────────────────────┘
```

| ID | Task | Size | Needs |
|---|---|---|---|
| E-01 | **Contract**: `ExploreState` (mood, places, selectedPlaceId, userLocation, permission, status), `ExploreIntent` (SelectMood, SelectPlace, CenterOnMe, OpenAccount, OpenMoodPicker, Search, SavePlace), `ExploreEffect` (NavigateToDetail, ShowAccountMenu, ShowMoodPicker, RequestLocationPermission) | M | F-03, F-04 |
| E-02 | **Location**: permission request flow, `LocationProvider` real implementation, fallback when denied (default area + banner) | M | F-05 |
| E-03 | **Map**: Google Map Compose using `res/raw/map_style.json`, camera centered on user, you-dot (blue, 18% halo) | M | F-02, E-02 |
| E-04 | Location FAB: recenter camera with animation | S | E-03, SH-12 |
| E-05 | **Slaps on map**: position each place by lat/lng, three-size ramp from match score, tilt within 6°, selected state (lift + outline), closing and closed variants | L | E-03, SH-04, SH-05 |
| E-06 | Top bar: search bar (tap opens search, mic icon) and avatar button | S | SH-02, SH-13 |
| E-07 | Mood chip row: selected chip uses the mood ink and tilts forward (-2.5°), `aria-pressed` equivalent via `selected` semantics | M | SH-06, F-09 |
| E-08 | **Bottom sheet** at ~40% height, drag handle, title ("Hungry, nearby") and count ("5 picks · within 1 km") | M | SH-14 |
| E-09 | Picks deck: horizontal pager of `PickCard`, BEST MATCH badge on first, "Walk there" and Save actions | M | SH-07, SH-08, SH-09 |
| E-10 | Map ↔ deck sync: tap a slap scrolls the deck to its card; swiping the deck selects the slap | M | E-05, E-09 |
| E-11 | **Peel and slap animation** when the mood changes (old layer peels off 320 ms, new slaps on with overshoot, 70 ms stagger). Use `SlapMotion` | L | E-05 |
| E-12 | Reduced-motion fallback (150 ms fade) | S | E-11 |
| E-13 | Loading, empty ("nothing open nearby") and error states | M | E-09 |
| E-14 | `ExploreViewModel`: loads places for mood + location, sorts (best match first, closed last), handles all intents | L | E-01, F-06 |
| E-15 | ViewModel unit tests (mood change, sorting, permission denied, save) and one Compose UI test (tap mood, deck updates) | M | E-14 |

### 4. Mood picker

Modal sheet opened from Explore. Shares Explore's ViewModel state for the selected mood.

| ID | Task | Size | Needs |
|---|---|---|---|
| M-01 | **Contract**: `MoodPickerState` (moods with counts, selected, availability hint), `MoodPickerIntent` (Select, RemindMe, Dismiss) | S | F-03 |
| M-02 | Modal bottom sheet with scrim (ink 45%), drag handle, title "How do you feel?" | M | SH-14, SH-16 |
| M-03 | Mood rows: big mood word (46 px, narrow width), count on the right, selected row highlight | M | SH-06 |
| M-04 | **Low availability note**: when a mood has few open spots, show yellow note ("It's 10:05. Night out is mostly asleep.") with "Remind me at 20:00" | M | SH-15 |
| M-05 | Reminder scheduling (notification at opening time) using the fake settings first | M | F-05, M-04 |
| M-06 | `MoodPickerViewModel` + tests (counts, hint rules by time of day) | M | M-01, F-06 |

### 2. Place detail

| ID | Task | Size | Needs |
|---|---|---|---|
| P-01 | **Contract**: `PlaceDetailState` (place, whyItFits, labels, next place, saved flag), `PlaceDetailIntent` (WalkThere, ToggleSave, Share, OpenNext, Back), `PlaceDetailEffect` (OpenMapsWalking, ShowShareSheet, NavigateBack) | S | F-03, F-04 |
| P-02 | Map header with route preview and you-dot; app bar with floating Back and Share buttons | M | E-03, SH-13 |
| P-03 | **Hero slap**: big Kalam place name (46 px), band "Hello, eat at", address line, overlaps the sheet edge, tilt -3° | M | SH-04 |
| P-04 | **Fact strip**: three figures (walk time, open until, price) with hairline dividers, tabular numbers | S | SH-17 |
| P-05 | Section "Why it fits Hungry" (title style) + body text | S | n/a |
| P-06 | Label chips row (Quick bite, Counter seats, ...) wrapping layout | S | SH-18 |
| P-07 | Actions: "Walk there" (primary, 48 dp) and "Save" (tonal); open external maps with walking directions | M | SH-07 |
| P-08 | "Next slap" card linking to the next pick in the same mood | S | SH-19 |
| P-09 | Closed and closing states (warning ink, disabled walk, "Remind me") | S | P-07 |
| P-10 | `PlaceDetailViewModel` (loads by `placeId`) + tests | M | P-01, F-06 |

### 3. Been there

| ID | Task | Size | Needs |
|---|---|---|---|
| B-01 | **Contract**: `BeenState` (tab, weeks: list of week + visits, counts), `BeenIntent` (SelectTab, OpenPlace), `BeenEffect` | S | F-03, F-04 |
| B-02 | Header: display title "Been there", subtitle "14 places stamped · 6 this month" | S | SH-20 |
| B-03 | Tabs: "Stamped" and "Saved for later" (second tab navigates to or embeds Saved content, see [open decisions](#10-open-decisions)) | S | SH-21 |
| B-04 | Week section header ("This week", "Last week") | S | n/a |
| B-05 | **Been slap row**: mood band with day and time, Kalam place name, red BEEN stamp, overlap and alternating tilt (≤1.5°) | M | SH-04, SH-11 |
| B-06 | Empty state ("Nothing stamped yet, go slap somewhere") | S | B-05 |
| B-07 | `BeenViewModel`: group visits by week, counts + tests | M | B-01, F-06 |
| B-08 | How a place gets stamped (rule + button on Detail, or auto when near). **Needs product decision** | M | [open decisions](#10-open-decisions) |

### 5. Saved for later

| ID | Task | Size | Needs |
|---|---|---|---|
| V-01 | **Contract**: `SavedState` (filters, groups: openNow and later, counts), `SavedIntent` (ToggleFilter, Walk, Remind, Unsave, OpenPlace) | S | F-03, F-04 |
| V-02 | Header "Saved for later", subtitle "7 saved · 4 open right now" | S | SH-20 |
| V-03 | Filter chip row: "Closest first", "Open now (4)", mood filters with counts. Selected chip is yellow | M | SH-22 |
| V-04 | **Saved slap row**: mood band with "saved Mon", name + distance + hours, round Walk button | M | SH-04, SH-09 |
| V-05 | Status variants: **curling corner** for closing soon (+ warning hours), greyed and struck-through for closed, reminder pill | M | SH-05, SH-23 |
| V-06 | Groups: "Open now, close by" and "Later" | S | V-04 |
| V-07 | Empty state and unsave undo (snackbar) | S | V-04 |
| V-08 | `SavedViewModel`: live open/closed recalculation from the clock, filter logic + tests | M | V-01, F-06 |

### 6. Me

| ID | Task | Size | Needs |
|---|---|---|---|
| U-01 | **Contract**: `MeState` (profile, mood mix, settings), `MeIntent` (EditProfile, SetWalkingDistance, SetStartMood, ToggleReminder, ToggleRecap, SignOut), `MeEffect` | S | F-03, F-04 |
| U-02 | Profile header: large avatar, name (Archivo, **not** Kalam), neighborhood + "since March", edit button | M | SH-24 |
| U-03 | **Mood mix card**: segmented bar in the four mood inks + legend with counts | M | SH-25 |
| U-04 | Settings list: section subtitles (Around you, Reminders, Privacy), list rows with value, switch rows | M | SH-10, SH-26 |
| U-05 | Pickers for "Walking distance" and "Mood when I open the app" (dialogs or sheets) | M | SH-16 |
| U-06 | Sign out button, confirm if needed, then clear session and go to Login | S | L-08 |
| U-07 | `MeViewModel` + settings persistence (DataStore) + tests | M | U-01, F-06 |

### 7. Account menu (avatar dialog)

| ID | Task | Size | Needs |
|---|---|---|---|
| A-01 | **Contract**: `AccountState` (profile, counts, top mood), `AccountIntent` (Close, OpenSaved, OpenBeen, OpenSettings, OpenHelp, ManageAccount, SignOut) | S | F-03 |
| A-02 | Dialog shell: modal, scrim, 28 dp corners, Lift shadow, Account title + close, focus trap, back dismisses | M | SH-16 |
| A-03 | **"Hello, my name is" name tag**: red band + avatar + name + email | M | SH-04, SH-24 |
| A-04 | Fact strip with counts (stamped, saved, top mood) | S | SH-17 |
| A-05 | "Manage your account" button, divider, menu rows (Saved for later, Been there, Settings, Help and feedback), Sign out, Privacy and Terms footer | M | SH-10 |
| A-06 | Navigation from rows to Saved, Been, Me tabs; dialog closes | S | F-07 |
| A-07 | `AccountViewModel` + tests (can share a use case with Me) | S | A-01 |

### Phase 3: Integration and polish

**Owner: LEAD.**

| ID | Task | Size |
|---|---|---|
| I-01 | End-to-end happy path: Login, Explore, change mood, open Detail, Save, see it in Saved, stamp, see it in Been, Me, sign out | M |
| I-02 | Navigation QA: back stack, tab state restore, deep link to a place | M |
| I-03 | Accessibility audit: contrast (use `hello-deep` for warning text on faded stock), TalkBack, 48 dp targets, font scale 200% | M |
| I-04 | Performance: map with many slaps, jank check on the peel animation (baseline profile later) | M |
| I-05 | Replace fakes with the real data source once decided | L |
| I-06 | Release checklist: R8, icons, Play Store assets (already in `design-assets/playstore`) | S |

---

## 5. Step 3: Shared UI

**Goal:** build every reusable piece **once**, so screens look the same and PRs stay small.

**Where:** `app/src/main/java/com/example/slap/ui/components/`
**Owners:** Track B and Track C (see [Tracks](#tracks-work-lanes)).
**Rule:** if a composable is used by **two or more screens**, it belongs here. Screen-specific UI stays inside its feature package.

### 5.1 Component families

Almost everything in the design is a **sticker**: a rectangle with a colored band on top and a body below. We build one base `Sticker` and derive the rest from it.

```mermaid
flowchart TD
    Theme["SlapTheme: Color, Type, Shape, Motion (done)"]
    Theme --> Sticker["SH-01 Sticker base: band + body + tilt + shadow"]

    Sticker --> Slap["SH-04 MapSlap L/M/S"]
    Sticker --> Pick["SH-08 PickCard"]
    Sticker --> Hello["SH-03 HelloTag"]
    Sticker --> RowSlap["SH-09 ListSlap (Been, Saved rows)"]
    Slap --> Cond["SH-05 Sticker condition: open, curling, closed"]
    RowSlap --> Cond

    Theme --> Buttons["SH-07 Pill buttons: primary, tonal, outline"]
    Theme --> Chips["SH-06 MoodChip, SH-22 FilterChip, SH-18 LabelChip"]
    Theme --> Nav["SH-12/13 Nav bar, FAB, avatar, icon buttons"]
    Theme --> Sheets["SH-14/16 Bottom sheet, modal dialog"]
    Theme --> Lists["SH-10/26 ListItem, Switch"]
```

### 5.2 Component catalog

Specs come from `DESIGN.md`. **Always read the spec before building.**

#### Group 1: Sticker family (Track B)

| ID | Component | Key specs | Used by |
|---|---|---|---|
| **SH-01** | `Sticker` (base) | 3 dp corners, `stock` body, band slot, tilt param, Sticker shadow (3 dp), Lift when selected | All below |
| **SH-02** | `SlapSearchBar` | Pill, 52 dp, `stock`, placeholder `ink-mute`, search + mic icons | Explore |
| **SH-03** | `HelloTag` | Red band "Hello, my name is", Archivo 900 28 px name, avatar slot | Login, Account |
| **SH-04** | `MapSlap` (sizes L 156 / M 122 / S 98) | Band + Kalam name + distance, tilt up to 6° | Explore, Detail (hero variant), Been/Saved (list variant) |
| **SH-05** | `StickerCondition` | `Open`, `ClosingSoon` (26 dp curling corner, drop-shadow), `Closed` (`stock-faded`, grey band, struck-through name) | Explore, Saved, Detail |
| **SH-08** | `PickCard` | 312 dp wide, band, Kalam 31 px name, meta line, why text, actions, tilt ≤1.5° | Explore |
| **SH-09** | `ListSlap` + `WalkIconButton` | Band + row for Been and Saved, 40 dp round ink walk button | Been, Saved, Explore |
| **SH-11** | `BeenStamp` | Red "BEEN" text, 6 dp rounded outline, slight rotation | Been, Detail |
| **SH-19** | `NextSlapCard` | Band "Next slap · Hungry", name, meta | Detail |

#### Group 2: Controls (Track B)

| ID | Component | Key specs | Used by |
|---|---|---|---|
| **SH-06** | `MoodChip` | 48 dp, Archivo 28 px, 4 dp corners, selected = mood ink + text `stock` + tilt -2.5° | Explore, Mood picker |
| **SH-07** | `SlapButton` (Primary, Tonal, Outline) | Pill, 44 dp (48 detail, 40 notes), icon left, 14 px 700 label | Everywhere |
| **SH-18** | `LabelChip` | `stock`, 3 dp corners, label type | Detail |
| **SH-22** | `FilterChip` | 32 dp, 8 dp corners, selected = yellow with check | Saved |
| **SH-23** | `ReminderPill` | Yellow, pill, 28 dp, ink text | Saved, Mood picker |
| **SH-15** | `NoteSticker` | Yellow note, 4 dp corners, optional action button | Mood picker, Login error |

#### Group 3: Structure and layout (Track C)

| ID | Component | Key specs | Used by |
|---|---|---|---|
| **SH-10** | `SlapListItem` | 58 dp (52 in menus), title 16/600, supporting 13 px, trailing value or switch | Me, Account, Login |
| **SH-12** | `LocationFab` | 56 dp, 16 dp corners, `stock` | Explore, Detail |
| **SH-13** | `SlapIconButton` and `SlapAvatar` | Icon button 40 dp on `stock` with shadow; avatar 52 / 72 dp, postal blue, initials | Explore, Detail, Me, Account |
| **SH-14** | `SlapBottomSheet` | 28 dp top corners, grab handle, Sheet shadow (upward) | Explore, Mood picker |
| **SH-16** | `SlapModal` (scrim + dialog/sheet) | Scrim ink 45%, Lift shadow, focus trap, Esc/back dismiss | Account, Mood picker, Me pickers |
| **SH-17** | `FactStrip` | 3 columns, 24 px headline figure + label, hairline `concrete-deep` dividers, tabular nums | Detail, Account |
| **SH-20** | `ScreenHeader` | Display 56 px title (two lines), subtitle label | Been, Saved |
| **SH-21** | `SlapTabs` | Ink indicator, inactive `ink-soft` | Been |
| **SH-24** | `ProfileHeader` | Large avatar + name tag type + subtitle | Me, Account |
| **SH-25** | `MoodMixBar` | Segmented bar in 4 inks (26 dp, 3 dp corners) + legend | Me |
| **SH-26** | `SlapSwitch` | 52 x 32 dp, ink when on, yellow thumb 24 dp | Me |
| **SH-27** | `SlapNavBar` | 80 dp, `shell`, yellow 64 x 32 indicator, 4 items | App shell |

#### Group 4: Helpers (Track B)

| ID | Item | Notes |
|---|---|---|
| **SH-30** | `SlapIcons` | Wrap the 22 drawables in `res/drawable` as `Painter` helpers with content descriptions |
| **SH-31** | `Modifier.tilt(deg)` | Clamps to the Tilt Budget: `MapMax` 6° and `CardMax` 1.5° |
| **SH-32** | `Modifier.stickerShadow()` / `liftShadow()` | Uses `SlapElevation` |
| **SH-33** | `SlapAnimations` | `peelOff()` and `slapOn()` effects built on `SlapMotion`; auto reduced-motion fallback |
| **SH-34** | `StickerBand` text helper | Band type (800, 11 px, 0.08em, uppercase) in `stock` over any ink |
| **SH-35** | `UiState` helpers | `Loading` / `Empty` / `Error` full-screen composables in sticker style |

### 5.3 Rules for Shared UI

1. **Stateless.** Components take values and callbacks. No ViewModels, no repositories.
2. **Previews for every variant.** Open, closing, closed. Light theme. Font scale 1.0 and 2.0.
3. **Tokens only.** Use `MaterialTheme` and `Slap.*` values. No hard-coded colors, sizes or fonts.
4. **Semantics from day one.** `contentDescription`, `selected`, `role`, `stateDescription`.
5. **One PR per group or component.** Keep PRs small so screen devs can pick them up quickly.
6. **Component gallery.** Add a `ComponentGalleryScreen` (debug only) that shows everything on one scroll. It doubles as the visual QA page.
7. **Need a new variant?** Ask in the PR first. Do not fork a component inside a screen.

### 5.4 Suggested delivery order

| Order | Components | Why first |
|---|---|---|
| 1 | SH-30, 31, 32, 34 (helpers), SH-01 (Sticker), SH-07 (Buttons) | Everything depends on them |
| 2 | SH-04, 05 (MapSlap + condition), SH-06 (MoodChip), SH-27 (NavBar), SH-14 (Sheet) | Unblocks Explore and the app shell |
| 3 | SH-08, 09, 10, 13, 12 | Cards, rows, avatar, FAB |
| 4 | SH-03, 15, 16, 17, 20, 21, 22, 23, 24, 25, 26 | Screen-specific polish |
| 5 | SH-33 (animations), SH-35, gallery screen | Motion and QA |

---

## 6. Step 4: MVVM or MVI?

### 6.1 The short answer

> **Use MVI-style (unidirectional data flow) on top of Android's `ViewModel`.**
> One immutable `State`, user actions as `Intent`s, one-time `Effect`s.

In practice it is still a `ViewModel`. The difference from "classic" MVVM is that the contract is **strict and uniform**: the screen sends *one kind of thing in* (Intent) and observes *one thing out* (State).

### 6.2 The two options

```mermaid
flowchart LR
    subgraph MVVM["MVVM (classic)"]
        direction LR
        V1["View"] -- "calls functions" --> VM1["ViewModel"]
        VM1 -- "StateFlow A" --> V1
        VM1 -- "StateFlow B" --> V1
        VM1 -- "SharedFlow events" --> V1
    end

    subgraph MVI["MVI"]
        direction LR
        V2["View"] -- "Intent" --> VM2["ViewModel (reducer)"]
        VM2 -- "one State" --> V2
        VM2 -- "Effect" --> V2
    end
```

| | **MVVM (classic)** | **MVI** |
|---|---|---|
| State | Several observable fields | **One immutable `State` class** |
| User actions | Public functions (`onMoodClick()`) | **`Intent` sealed class** passed to one entry point |
| One-time events | Ad-hoc `SharedFlow`/`Channel` | Dedicated **`Effect`** stream |
| Boilerplate | Low | Medium (state, intent, effect per screen) |
| Debugging | Harder when state is spread over many fields | **Easy**: log every Intent and the State after it |
| Impossible states | Possible (e.g. `loading = true` and `error != null`) | Avoidable with sealed states |
| Testing | Test functions + several flows | Send Intent, assert **one** State |
| Fit with Compose | Good | **Excellent** (Compose renders a function of state) |

### 6.3 Why MVI fits Slap

**1. Explore has many pieces of state that depend on each other.**
Selected mood, places on the map, selected slap, deck scroll position, location permission, open dialogs. One `ExploreState` keeps the **map and the deck in sync** by construction. With separate flows it is easy for the map to show Chill while the deck still shows Hungry.

```mermaid
stateDiagram-v2
    [*] --> Loading
    Loading --> Ready: places loaded
    Loading --> Error: failed
    Error --> Loading: Retry
    Ready --> Ready: SelectMood / SelectPlace
    Ready --> MoodPickerOpen: OpenMoodPicker
    MoodPickerOpen --> Ready: Select / Dismiss
    Ready --> AccountOpen: OpenAccount
    AccountOpen --> Ready: Close
    Ready --> NoLocation: Permission denied
    NoLocation --> Ready: Permission granted
```

**2. The design is made of states.** Sticker condition (open, closing, closed), empty moods ("Night out is mostly asleep"), loading and error states. These are the **exact cases a sealed `State` forces us to handle**.

**3. Many screens share the same shape.** Saved, Been, Me and Account are all "load data, show it, react to taps". One pattern means any dev can open any screen and understand it in a minute.

**4. Team of several developers.** A fixed contract per screen (`State`, `Intent`, `Effect`) lets UI and ViewModel work **in parallel** after the first task (the `-01` contract task). It also makes code review fast.

**5. Easier to test and debug.** Every bug report becomes: *"Given this State, after this Intent, we expected that State."*

**6. Compose-friendly.** Compose is already "UI = f(state)". MVI matches that model directly.

### 6.4 What MVI costs, and how we limit it

| Cost | How we keep it small |
|---|---|
| More files per screen | One file `XContract.kt` holds State, Intent, Effect together |
| Boilerplate | Shared `MviViewModel` base class (task **F-03**) |
| "Overkill" for simple screens | Simple screens have tiny contracts. Be consistent anyway |
| Big state recompositions | Use `@Immutable` / `@Stable`, split large states with `ImmutableList`, hoist `derivedStateOf` |

> **Not full "pure" MVI.** We do **not** build a custom store library, middleware, or time-travel debugging. We use `ViewModel` + `StateFlow` + `Channel`. Anything more needs the Lead's approval.

### 6.5 The pattern in code

**Contract** (one file per screen):

```kotlin
// ui/explore/ExploreContract.kt
@Immutable
data class ExploreState(
    val mood: Mood = Mood.Hungry,
    val places: List<PlaceUi> = emptyList(),
    val selectedPlaceId: String? = null,
    val status: Status = Status.Loading,
) {
    sealed interface Status { data object Loading : Status; data object Ready : Status; data class Error(val msg: String) : Status }
}

sealed interface ExploreIntent {
    data class SelectMood(val mood: Mood) : ExploreIntent
    data class SelectPlace(val id: String) : ExploreIntent
    data object OpenAccount : ExploreIntent
}

sealed interface ExploreEffect {
    data class NavigateToDetail(val placeId: String) : ExploreEffect
    data object ShowAccountMenu : ExploreEffect
}
```

**Base class** (written once in F-03):

```kotlin
abstract class MviViewModel<S, I, E>(initial: S) : ViewModel() {
    private val _state = MutableStateFlow(initial)
    val state: StateFlow<S> = _state.asStateFlow()

    private val _effects = Channel<E>(Channel.BUFFERED)
    val effects: Flow<E> = _effects.receiveAsFlow()

    abstract fun onIntent(intent: I)

    protected fun setState(reduce: S.() -> S) = _state.update { it.reduce() }
    protected fun sendEffect(effect: E) = viewModelScope.launch { _effects.send(effect) }
}
```

**Screen** (stateful wrapper + stateless content, so previews are easy):

```kotlin
@Composable
fun ExploreRoute(vm: ExploreViewModel = hiltViewModel(), onNavigate: (ExploreEffect) -> Unit) {
    val state by vm.state.collectAsStateWithLifecycle()
    CollectEffects(vm.effects, onNavigate)
    ExploreScreen(state = state, onIntent = vm::onIntent)   // stateless, previewable
}
```

### 6.6 Data flow through the layers

```mermaid
sequenceDiagram
    actor User
    participant UI as Composable (ExploreScreen)
    participant VM as ExploreViewModel
    participant Repo as PlacesRepository
    User->>UI: taps "Chill"
    UI->>VM: onIntent(SelectMood(Chill))
    VM->>VM: setState { loading }
    VM->>Repo: placesFor(Chill, location)
    Repo-->>VM: List of Place
    VM->>VM: setState { ready, places sorted }
    VM-->>UI: new ExploreState
    UI->>UI: peel old slaps, slap on new ones
    User->>UI: taps a slap
    UI->>VM: onIntent(SelectPlace(id))
    VM-->>UI: state.selectedPlaceId = id (deck scrolls)
```

### 6.7 Rules

1. State is **immutable** (`data class` + `copy`). Never expose `MutableStateFlow`.
2. The UI **only** talks to the ViewModel through `onIntent`.
3. **Navigation, toasts, permission requests** are `Effect`s, not state.
4. Composables **never** call repositories.
5. Every ViewModel has unit tests: *Intent in, State out*.
6. Keep business rules in the **domain layer** (use cases), not in composables.

---

## 7. Project structure

Single module (`:app`), **package by feature**. We can split into Gradle modules later if build times demand it.

```text
app/src/main/java/com/example/slap/
├── MainActivity.kt
├── SlapApp.kt                  # root: theme + nav host + auth gate
├── navigation/                 # routes, NavHost, bottom-nav setup
├── core/
│   └── mvi/                    # MviViewModel, CollectEffects
├── domain/
│   ├── model/                  # Mood, Place, PlaceStatus, Visit, UserProfile
│   ├── repository/             # interfaces only
│   └── usecase/                # business rules (sort by match, open state)
├── data/
│   ├── fake/                   # mockup data (Phase 0)
│   └── ...                     # real sources later (undecided)
├── ui/
│   ├── theme/                  # (exists) Color, Type, Shape, Motion, Theme
│   ├── components/             # SHARED UI (section 5)
│   └── gallery/                # debug component gallery
└── feature/
    ├── login/                  # LoginContract, LoginViewModel, LoginScreen
    ├── explore/
    ├── moodpicker/
    ├── placedetail/
    ├── been/
    ├── saved/
    ├── me/
    └── account/
```

```mermaid
flowchart TD
    UI["feature/*: Screen + ViewModel"] --> Domain["domain: models, use cases, repository interfaces"]
    UI --> Comp["ui/components (Shared UI)"]
    Comp --> Theme["ui/theme"]
    Data["data: implementations"] --> Domain
    Domain -.->|"no Android imports"| X["(pure Kotlin)"]
```

**Dependency rule:** arrows point inward. `domain` never imports `ui` or `data`. `feature/a` never imports `feature/b` (use navigation).

---

## 8. Roadmap and dependencies

```mermaid
flowchart LR
    P0["Phase 0<br/>Foundation (A)"] --> P1["Phase 1<br/>Shared UI (B, C)"]
    P0 --> P2
    P1 --> P2["Phase 2<br/>Screens in parallel (D, E, F)"]
    P2 --> P3["Phase 3<br/>Integration and polish (LEAD)"]
```

| Phase | Goal | Tracks | Exit criteria |
|---|---|---|---|
| **0. Foundation** | Everyone can start without blocking | A, LEAD | App runs with nav shell and fake data; `MviViewModel` merged; all `-01` contracts merged |
| **1. Shared UI** | Reusable sticker kit | B, C | Delivery order 1 to 3 in [5.4](#54-suggested-delivery-order) merged; gallery screen shows them |
| **2. Screens** | All screens work with fakes | D, E, F | Each screen: contract, ViewModel, UI, tests, previews done |
| **3. Integration** | One working product | LEAD + all | Happy path (I-01) passes; a11y audit (I-03) done |

**Screens start in Phase 0, not after Phase 1.** Each screen dev can begin with the `-01` contract and the ViewModel while Shared UI is being built. Use plain Material components as temporary stand-ins and swap them later.

### Critical path

```mermaid
flowchart LR
    F02["F-02 deps"] --> F03["F-03 MVI base"]
    F03 --> X01["all -01 contracts"]
    X01 --> VM["ViewModels"]
    F04["F-04 models"] --> F05["F-05 interfaces"] --> F06["F-06 fakes"] --> VM
    SH01["SH-01 Sticker"] --> SH04["SH-04 MapSlap"] --> E05["E-05 slaps on map"]
    VM --> I01["I-01 end-to-end"]
    E05 --> I01
```

### Suggested order per track

| Track | First week | Then |
|---|---|---|
| **A** | F-01 to F-08 | F-09, F-10, L-03, then help with I-05 |
| **B** | SH-30 to SH-34, SH-01, SH-07 | SH-04/05, 06, 08, 09, 11, 02, 03 |
| **C** | SH-27, SH-14, SH-10 | SH-12/13, 16, 17, 20 to 26 |
| **D** | L-01, L-02, L-07 | L-04 to L-09, then U-xx, A-xx |
| **E** | E-01, E-02, E-14 | E-03 to E-13, then M-xx |
| **F** | P-01, B-01, V-01, ViewModels | P-02 to P-09, B-02 to B-07, V-02 to V-07 |

---

## 9. Working agreements

### Branches and commits

- Branch: `feature/<task-id>-short-name`, for example `feature/E-05-map-slaps`.
- Commits: [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`), matching the existing history.
- One task per PR when possible. Keep PRs under ~400 changed lines.
- No direct commits to `main`.

### Definition of Done (every task)

- [ ] Matches `designs.html` and `DESIGN.md` (tokens, sizes, type, tilt)
- [ ] Follows the MVI pattern ([6.7](#67-rules))
- [ ] Previews for all states (and font scale 2.0 for text-heavy UI)
- [ ] Unit tests for ViewModels and use cases; UI test for key flows
- [ ] Accessibility: labels, roles, 48 dp targets, contrast
- [ ] Strings in `strings.xml` (no hard-coded text)
- [ ] `./gradlew :app:assembleDebug` and tests pass
- [ ] PR description links the task ID and includes a screenshot

### PR review checklist (Lead)

- [ ] Does it respect the design rules in [3.4](#34-design-rules-every-screen-must-follow)?
- [ ] Is anything reusable that should be in Shared UI?
- [ ] Is the UI stateless where it should be?
- [ ] Are effects used for one-time events?

### Communication

- Blocked for more than half a day? Tell the Lead right away.
- Design question? Ask before inventing. Do not add colors, sizes, fonts or sticker states that are not in `DESIGN.md`.
- Update the checkbox status in this file when you finish a task.

---

## 10. Open decisions

| # | Decision | Owner | Needed by | Recommendation |
|---|---|---|---|---|
| 1 | **Sign-in methods** (Google, email, anonymous "skip") | Product + Design | Before L-04 | Google first; add email if the design needs it |
| 2 | **Login screen design** | Design | Before L-04 | Use the proposal in [section L](#l-login-new-not-in-the-mockup) as the starting point |
| 3 | **Places data source** (Google Places, own API, other) | Product + Lead | Before I-05 | Stay on fakes until decided |
| 4 | **DI library** (Hilt vs Koin vs manual) | Lead | Before F-02 | Hilt (standard on Android, good Compose integration) |
| 5 | **Map SDK** | Lead | Before E-03 | Google Maps Compose (the repo already ships a Google `map_style.json`) |
| 6 | **How a place gets "stamped"** | Product | Before B-08 | Button on Detail first; auto-detect later |
| 7 | **Been's "Saved for later" tab**: duplicate of Saved screen? | Design | Before B-03 | Keep one Saved screen; remove the duplicate tab or make it a shortcut |
| 8 | **Dark theme** | Design | Not blocking | Out of scope. Do not invert tokens |
| 9 | **Reviews, ratings, sharing** | Product | Not blocking | Out of scope for v1 |
| 10 | **Placeholder content**: mockup places are fake | Lead | Always | Never present fake data as real in a release build |

---

*Last updated by the Team Lead. Edit this file as decisions are made and tasks are finished.*
