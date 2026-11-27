# Leadership Guide: How to Build a Project Plan

> **Audience:** developers who may lead a project someday, and teammates who want to understand *why* the Slap plan looks the way it does.
> **Companion to:** [`PROJECT_PLAN.md`](./PROJECT_PLAN.md). That file is the **result**. This file is the **thinking** behind it.

---

## Table of contents

1. [The mindset](#1-the-mindset)
2. [The process at a glance](#2-the-process-at-a-glance)
3. [Step 1: Understand the goal](#step-1-understand-the-goal)
4. [Step 2: Take stock of what exists](#step-2-take-stock-of-what-exists)
5. [Step 3: Find the gaps](#step-3-find-the-gaps)
6. [Step 4: Break the work down](#step-4-break-the-work-down)
7. [Step 5: Find what is shared](#step-5-find-what-is-shared)
8. [Step 6: Make the big technical decisions](#step-6-make-the-big-technical-decisions)
9. [Step 7: Define contracts so people can work in parallel](#step-7-define-contracts-so-people-can-work-in-parallel)
10. [Step 8: Order the work and find the critical path](#step-8-order-the-work-and-find-the-critical-path)
11. [Step 9: Assign ownership](#step-9-assign-ownership)
12. [Step 10: Set the rules of the road](#step-10-set-the-rules-of-the-road)
13. [Step 11: Write it down simply](#step-11-write-it-down-simply)
14. [Step 12: Review, run and adapt](#step-12-review-run-and-adapt)
15. [Checklists](#checklists)
16. [Common mistakes](#common-mistakes)
17. [Worked example: how Slap followed these steps](#worked-example-how-slap-followed-these-steps)

---

## 1. The mindset

A leader's job is **not** to write the most code. It is to make it easy for everyone else to write good code without waiting for each other.

| Question the leader keeps asking | Why |
|---|---|
| **"What are we really trying to achieve?"** | Prevents building the wrong thing well |
| **"What could block someone?"** | Blockers cost more than slow code |
| **"What decision, if made late, hurts most?"** | Architecture is cheap on day 1 and expensive on day 60 |
| **"Can two people do this at the same time?"** | Parallel work is how teams go faster |
| **"Will a new developer understand this in 10 minutes?"** | Simple and consistent beats clever |
| **"What don't we know yet?"** | Unknowns should be written down, not hidden |

### Five principles

1. **Clarity over cleverness.** A plan people understand gets followed. A perfect plan nobody reads does not.
2. **Decide early, decide once.** Write the decision and the reason, so nobody re-debates it.
3. **Contracts before code.** Agree on the shape of things, then build in parallel.
4. **Small, finishable pieces.** If a task cannot be finished and reviewed in two days, split it.
5. **The plan is alive.** It will change. Update it instead of ignoring it.

---

## 2. The process at a glance

```mermaid
flowchart TD
    S1["1. Understand the goal"] --> S2["2. Take stock of what exists"]
    S2 --> S3["3. Find the gaps"]
    S3 --> S4["4. Break the work down"]
    S4 --> S5["5. Find what is shared"]
    S5 --> S6["6. Make big technical decisions"]
    S6 --> S7["7. Define contracts"]
    S7 --> S8["8. Order the work, find critical path"]
    S8 --> S9["9. Assign ownership"]
    S9 --> S10["10. Set the rules of the road"]
    S10 --> S11["11. Write it down simply"]
    S11 --> S12["12. Review, run, adapt"]
    S12 -. "new info" .-> S3
```

| Phase | Steps | Output |
|---|---|---|
| **Understand** | 1 to 3 | A clear picture of goal, current state and gaps |
| **Design** | 4 to 7 | Tasks, shared parts, architecture and contracts |
| **Organize** | 8 to 10 | Order, owners and working rules |
| **Communicate** | 11 to 12 | A document the team uses and keeps updated |

---

## Step 1: Understand the goal

**Question:** *What problem are we solving, for whom, and how will we know it worked?*

**Do**
- Read the product brief and the design **end to end** before planning anything.
- Write the purpose in one sentence.
- Write the **principles** the product must follow. They become review criteria later.
- Separate **must have** from **nice to have**.

**Ask**
- Who is the user?
- What is the one thing the app must do well?
- What is explicitly **out of scope**?

**Output:** a short "What we are building" section.

> **Slap example:** "Recommend nearby places by mood, as stickers on a map." Three principles came straight from `PRODUCT.md` (mood first, close beats complete, every pick answers "how far and why").

---

## Step 2: Take stock of what exists

**Question:** *What is already done? What can we reuse?*

**Do**
- Look at the repo: folders, dependencies, git history, README.
- Look at the design assets: tokens, icons, fonts, specs.
- List what is **done** and what is **missing** in two tables.

**Why it matters:** planning work that already exists wastes time. Missing something that exists breaks consistency.

**Output:** a "what exists / what is missing" table.

> **Slap example:** the theme, icons and fonts were done. All screens, navigation and data were missing. We did not plan to rebuild the theme.

---

## Step 3: Find the gaps

**Question:** *What is missing, unclear or contradictory?*

Gaps come in four types:

| Type | Example from Slap | What to do |
|---|---|---|
| **Missing screen or feature** | No Login screen in the design | Propose something and ask for sign-off |
| **Undecided product question** | Where does place data come from? | Log it as an open decision, plan around it with fakes |
| **Contradiction** | "Been" has a "Saved" tab but Saved is also its own screen | Flag it, recommend one option |
| **Missing technical piece** | No navigation, no ViewModel dependency | Add it to the foundation phase |

**Rule:** never silently invent. Either **propose and mark it as a proposal**, or **ask**. Hidden assumptions become late surprises.

**Output:** an **Open decisions** table with owner, deadline and a recommendation.

---

## Step 4: Break the work down

**Question:** *What are the pieces, and are they small enough?*

Work down in three levels:

```mermaid
flowchart TD
    G["Goal"] --> Sc["Screens or features"]
    Sc --> M["Main tasks"]
    M --> Sub["Subtasks"]
```

**How to do it**
1. List every screen or feature from the design.
2. For each, write the **main tasks** (what the user sees and does).
3. For each main task, write **subtasks**: small, testable, with an owner-sized scope.
4. Give each subtask an **ID**, a **size** (S, M, L) and what it **needs**.

**A good subtask**
- Starts with a verb ("Build the fact strip").
- Has a clear finish line.
- Fits in half a day to two days.
- Names its dependencies.

**A bad subtask:** "Do Explore screen." Too big, no finish line.

**Always include non-visual work:** loading, empty and error states, accessibility, tests, ViewModel, navigation.

**Output:** task tables per screen.

---

## Step 5: Find what is shared

**Question:** *What will be built more than once if we do not stop it?*

**Do**
- Scan all screens and look for repeated UI: buttons, cards, rows, headers, chips.
- Group them into **families** and find the **base** they share.
- Move them into a **Shared UI** section with one owner.

**Test:** *Is this used by two or more screens?* If yes, it is shared.

**Why it matters**
- Screens look the same without constant policing.
- Bugs get fixed once.
- Reviews are faster.

```mermaid
flowchart LR
    Base["Base component"] --> A["Variant A"]
    Base --> B["Variant B"]
    Base --> C["Variant C"]
```

> **Slap example:** almost everything was a "sticker" (band + body). One `Sticker` base produced the map slap, pick card, list rows and the name tag.

**Output:** a component catalog with specs, owners, delivery order and rules (stateless, previews, tokens only).

---

## Step 6: Make the big technical decisions

**Question:** *Which decisions are expensive to change later?*

Focus on the **few** decisions that shape everything. Do not decide every detail.

| Typical big decision | Why it is expensive later |
|---|---|
| **State pattern** (MVVM, MVI) | Touches every screen |
| **Navigation approach** | Touches every screen and the back stack |
| **Dependency injection** | Touches every class |
| **Module structure** | Hard to move code around later |
| **Data layer boundary** (interfaces + fakes) | Decides how much you depend on an undecided backend |
| **Third-party SDKs** (maps, auth) | Hard to replace |

### How to decide: a repeatable method

1. **State the problem** in one sentence.
2. **List 2 to 3 real options.**
3. **Compare them against the project's needs**, not in general.
4. **Pick one and give the reasons.** Include the costs honestly.
5. **Say how you will limit the downside.**
6. **Write it down** so it is not re-debated.

**Decision template**

```text
Decision:      <what we are choosing>
Options:       A, B, C
Chosen:        B
Why:           <2 to 4 reasons tied to THIS project>
Costs:         <what we give up>
Mitigation:    <how we limit the costs>
Revisit when:  <condition that would reopen this>
```

> **Slap example:** MVI over classic MVVM, because Explore has many interdependent states and the design is full of states (open, closing, closed, empty). Cost: more boilerplate, limited by one base class and one contract file per screen.

**Rule:** if the team can disagree for a week on something that does not matter, the leader decides and moves on. Reserve debate for decisions that are **hard to reverse**.

---

## Step 7: Define contracts so people can work in parallel

**Question:** *What do people need to agree on so they do not wait for each other?*

A **contract** is the agreed shape of the connection between two pieces of work.

| Contract | Between | Example |
|---|---|---|
| **State / Intent / Effect** | UI and ViewModel | `ExploreState`, `ExploreIntent` |
| **Repository interface** | ViewModel and data | `PlacesRepository` |
| **Component API** | Shared UI and screens | `MapSlap(name, distance, condition, size)` |
| **Navigation routes** | Screens | `placeDetail/{id}` |

**The trick:** make the **contract the first task** of each piece of work. Once merged:

```mermaid
flowchart LR
    C["Contract merged"] --> UI["Dev 1: builds the UI with fake state"]
    C --> VM["Dev 2: builds the ViewModel and tests"]
    C --> Data["Dev 3: builds the data source"]
```

Use **fakes** for anything undecided or not yet built. The team never waits for a backend.

---

## Step 8: Order the work and find the critical path

**Question:** *What must happen first? What can happen at the same time?*

**Do**
1. Draw the **dependencies** between tasks (what needs what).
2. Group the work into **phases**.
3. Find the **critical path**: the longest chain of dependent tasks. Anything on it delays the whole project.
4. Put the **critical path first** and give it your best attention.
5. Look for work that **does not depend on anything** and start it now.

```mermaid
flowchart LR
    P0["Phase 0: Foundation"] --> P1["Phase 1: Shared parts"]
    P0 --> P2["Phase 2: Features in parallel"]
    P1 --> P2
    P2 --> P3["Phase 3: Integration and polish"]
```

**Good phase design**
- **Phase 0** unblocks everyone (setup, base classes, contracts, fakes). Keep it short.
- Later phases run **in parallel** tracks.
- The last phase **integrates** and verifies the whole flow end to end.
- Each phase has **exit criteria**: how we know it is done.

**Tip:** do not make features wait for polish. Let screen developers start with temporary stand-ins and swap in the shared components when ready.

---

## Step 9: Assign ownership

**Question:** *Who owns each piece, so that nobody edits the same files at once?*

**Do**
- Split work into **tracks** (lanes), one owner each.
- Give each track a clear **area of the codebase**.
- Make the leader a track too: architecture, review, integration.
- Prefer **vertical ownership** (one dev owns a screen end to end) for features, and **horizontal ownership** (one dev owns a layer or kit) for shared code.

| Good ownership | Bad ownership |
|---|---|
| "Track E owns `feature/explore`" | "Everyone works on Explore" |
| One owner per shared component | Several people editing the same component |
| Leader reviews all PRs touching shared code | Shared code changed without review |

**Plan for people, not just tasks.** Balance load, mix hard and easy work, and make sure nobody is the single point of failure for something critical.

---

## Step 10: Set the rules of the road

**Question:** *What rules keep quality and consistency without constant supervision?*

Write down **few, clear, checkable** rules.

| Area | Example rule |
|---|---|
| **Git** | Branch per task; Conventional Commits; no direct commits to `main` |
| **PR size** | Under ~400 changed lines |
| **Definition of Done** | Matches design, tests pass, previews, accessibility, strings in resources |
| **Architecture** | UI never calls repositories; one-time events are Effects |
| **Design** | Tokens only; no new colors or sizes without approval |
| **Communication** | Blocked more than half a day? Say so immediately |

**Make rules checkable.** A checklist item such as "previews for all states" can be verified. "Write clean code" cannot.

**Rules should be few.** Ten rules people remember beat fifty they ignore.

---

## Step 11: Write it down simply

**Question:** *Can a new teammate understand this without asking me?*

### Writing guidelines

| Do | Avoid |
|---|---|
| Short sentences, plain words | Long paragraphs and jargon |
| **Tables** for lists of things | Walls of text |
| **Diagrams** for flows and structure | Describing a flow in three paragraphs |
| One idea per section | Mixing decisions, tasks and rules |
| Examples and small code snippets | Abstract descriptions only |
| A table of contents and consistent headings | Making people hunt |
| IDs for every task (`E-05`) | "That map thing" |

### Which diagram for what

| You want to show | Use |
|---|---|
| Screen navigation, dependencies, layers | **Flowchart** |
| Who talks to whom over time | **Sequence diagram** |
| States of one screen or object | **State diagram** |
| Phases and ordering | **Flowchart** with phases (or Gantt for dates) |
| UI layout idea | **ASCII wireframe** |

### Recommended structure of a plan

1. What we are building (goal, principles, what exists)
2. How the team works (roles and tracks)
3. Tasks per screen or feature
4. Shared parts
5. Technical decisions with reasons
6. Project structure
7. Roadmap and dependencies
8. Working agreements
9. **Open decisions**

**Output:** a markdown file in the repo, versioned with the code, next to the work.

---

## Step 12: Review, run and adapt

**Question:** *How do we keep the plan true after day 1?*

**Before sharing**
- Re-read as a new developer. Is anything unclear?
- Check each task has an owner, a size and its dependencies.
- Check every open decision has an owner and a date.
- Ask one teammate to try to start working from the document alone.

**While running**

| Habit | How |
|---|---|
| **Track progress** | Checkboxes in the plan or a board with the same task IDs |
| **Short syncs** | Daily or every other day: done, doing, blocked |
| **Unblock first** | The leader's first job each day is to remove blockers |
| **Review fast** | Small PRs reviewed within a day keep everyone moving |
| **Integrate early** | Run the happy path end to end as soon as possible, not only at the end |
| **Update the plan** | Change it when reality changes. Note what changed and why |
| **Retrospective** | After each phase: what worked, what to change |

```mermaid
flowchart LR
    Plan["Plan"] --> Build["Build"] --> Review["Review and integrate"] --> Learn["Learn"] --> Plan
```

---

## Checklists

### Before you start planning

- [ ] I read the whole brief and design
- [ ] I can state the goal in one sentence
- [ ] I know what is in and out of scope
- [ ] I looked at the existing code and assets

### Before you share the plan

- [ ] Every screen or feature has main tasks and subtasks
- [ ] Shared parts are identified with an owner
- [ ] Big technical decisions are written with reasons
- [ ] Contracts come first in each piece of work
- [ ] Phases have exit criteria
- [ ] Every track has an owner
- [ ] Rules and Definition of Done are written
- [ ] Open decisions have an owner and a recommendation
- [ ] There are diagrams where flows are complex
- [ ] A new teammate could start from this file

### Weekly leader routine

- [ ] Remove blockers
- [ ] Review PRs
- [ ] Check the critical path
- [ ] Update the plan and open decisions
- [ ] Run the app end to end
- [ ] Talk to each owner briefly

---

## Common mistakes

| Mistake | Better |
|---|---|
| Planning in too much detail too early | Detail the near phases; keep later ones lighter |
| Planning too little, then blocking everyone | Do the foundation and contracts first |
| Deciding silently | Write the decision and the reason |
| Inventing missing design | Propose, label it a proposal, get sign-off |
| Waiting for a backend | Use interfaces and fakes |
| Everyone builds their own button | Shared UI with one owner |
| Giant tasks | Split until each is finishable in 2 days |
| Overengineering the architecture | Use the simplest pattern that fits; limit custom tooling |
| Leader becomes the bottleneck | Delegate, write rules, review small PRs quickly |
| Plan goes stale | Update it as part of finishing tasks |
| Hiding unknowns | List them as open decisions |

---

## Worked example: how Slap followed these steps

| Step | What we did on Slap | Where to see it in `PROJECT_PLAN.md` |
|---|---|---|
| 1. Goal | Mood-based nearby places as stickers; 3 product principles | Section 1 |
| 2. Stock | Theme, icons, fonts done; screens and navigation missing | Section 1 |
| 3. Gaps | Login missing; data source undecided; duplicate Saved tab | Sections 4 (Login) and 10 |
| 4. Breakdown | 7 design frames became screens, main tasks, then ID'd subtasks | Sections 3 and 4 |
| 5. Shared | Found the sticker family and ~35 shared components | Section 5 |
| 6. Decisions | MVI over MVVM, package by feature, fakes first, Hilt and Maps proposed | Sections 6, 7, 10 |
| 7. Contracts | Every screen starts with a `-01` State/Intent/Effect task | Section 4 |
| 8. Order | Phases 0 to 3 and a critical path diagram | Section 8 |
| 9. Ownership | Tracks LEAD, A to F | Section 2 |
| 10. Rules | Branching, Definition of Done, PR checklist | Section 9 |
| 11. Writing | Tables, mermaid diagrams, ASCII wireframes, IDs | Whole document |
| 12. Adapt | Checklist boxes and a "last updated" line to keep it alive | Section 9 |

---

*Use this guide as a template. For the next feature or project, walk the 12 steps in order and write one short section for each.*
