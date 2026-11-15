# Slap: Android asset kit

Everything the Android app needs from the design in `../DESIGN.md` and `../designs.html`. The structure under `android/res/` mirrors an Android module's `res/` folder, so importing it is a copy, not a conversion.

> **Working name.** "Slap" is the design system's name. The product name is still undecided, so swap `wordmark_slap.xml` and the feature graphic when it's chosen.

## Import in 3 steps

1. **Resources:** copy the *contents* of `android/res/` into `app/src/main/res/` and merge folders. Value files (`slap_colors.xml`, `slap_themes.xml`, ...) and every value inside them are prefixed `slap_`, so they won't overwrite or clash with what the project already has. The only generic names are the UI icons (`ic_back`, `ic_search`, ...) and the launcher files, which are meant to replace the defaults.
2. **Compose (optional):** copy `android/compose/*.kt` into your theme package, then change the `package` line (and the `com.example.slap.R` import in `Type.kt`) to match your app.
3. **Gradle + manifest:**

```kotlin
// app/build.gradle.kts
dependencies {
    implementation("com.google.android.material:material:1.12.0")   // Material 3 XML theme
    implementation("androidx.core:core-splashscreen:1.0.1")           // Android 12+ splash
}
```

```xml
<!-- AndroidManifest.xml -->
<application
    android:icon="@mipmap/ic_launcher"
    android:roundIcon="@mipmap/ic_launcher_round"
    android:theme="@style/Theme.Slap">
    <activity android:name=".MainActivity" android:theme="@style/Theme.Slap.Starting" ... />
</application>
```

In `MainActivity.onCreate`, call `installSplashScreen()` before `super.onCreate()`, then `enableEdgeToEdge()`. In Compose, wrap the app in `SlapTheme { ... }`.

## What's in the kit

| Path | What it is |
|---|---|
| `res/mipmap-anydpi-v26/` | Adaptive launcher icon (background, foreground, **monochrome** for Android 13 themed icons) |
| `res/mipmap-{m,h,xh,xxh,xxxh}dpi/` | Legacy PNG launcher icons (square + round) for API < 26 |
| `res/drawable/ic_launcher_*.xml` | The adaptive icon layers as vectors (108dp canvas, art inside the 66dp safe zone) |
| `res/drawable/ic_splash.xml` | Splash-screen icon (the sticker without the map) |
| `res/drawable/ic_stat_slap.xml` | Notification small icon (white silhouette, for "Remind me" alerts) |
| `res/drawable/ic_*.xml` | The 21 UI icons from the mockups: 24dp, 2dp round stroke, theme-tinted |
| `res/drawable/stamp_been.xml` | The red BEEN rubber stamp, outlined (no font needed) |
| `res/drawable/wordmark_slap.xml` | The wordmark, outlined |
| `res/font/` | Archivo static cuts (condensed widths pre-baked) + Kalam Bold, plus the `archivo.xml` family |
| `res/values/slap_colors.xml` | Full palette + mood inks, each annotated with its one job |
| `res/values/slap_themes.xml` | `Theme.Slap` (Material 3 roles mapped to the palette) + `Theme.Slap.Starting` |
| `res/values/slap_type.xml` | `TextAppearance.Slap.*`: every text style in DESIGN.md, mapped to M3 roles in the theme |
| `res/values/slap_dimens.xml`, `slap_integers.xml` | Spacing, corners, the 3-step slap size ramp, control sizes, motion timings |
| `res/interpolator/` | `slap_overshoot` (stick) and `slap_ease_out` (peel) |
| `res/raw/map_style.json` | Google Maps style: concrete ground, pale streets, park green, POIs and transit hidden |
| `compose/` | `Color.kt`, `Type.kt`, `Shape.kt` (incl. `CurlCornerShape`), `Motion.kt`, `Theme.kt` |
| `svg/` | SVG sources of every icon and brand mark, for Figma or web |
| `playstore/` | `icon-512.png` and `feature-graphic-1024x500.png` |
| `fonts/` | The original variable Archivo and Kalam files, with their OFL licenses (ship these license files) |
| `source/` | The scripts that generated all of this (see Provenance) |

## Which font file for which style

The condensed look comes from Archivo's width axis. To make it work on every API level without variation settings, the widths are baked into static files:

| File | Weight / width | Used for |
|---|---|---|
| `archivo_display_black` | 900 / 68% | Display, mood words (picker), BEEN stamp |
| `archivo_mood_black` | 900 / 72% | Mood chips |
| `archivo_headline_black` | 900 / 78% | Headlines, section titles |
| `archivo` family | 400, 600, 700, 800 / 100% | Body, labels, buttons, tabs, sticker bands |
| `kalam_bold` | 700 | **Place names only** |

Uppercase styles (Display, mood words, Headline, Title, Band) set `textAllCaps` in XML; in Compose, call `.uppercase()` on the string.

## Using the pieces

- **Map:** `googleMap.setMapStyle(MapStyleOptions.loadRawResourceStyle(context, R.raw.map_style))`, or `MapProperties(mapStyleOptions = ...)` in Maps Compose. Readable text stays on stickers, so the style leaves only street names on the map.
- **Mood colour:** `Mood.Hungry.ink` in Compose, `@color/slap_mood_hungry` in XML. Band text is always `slap_stock`.
- **Closing-soon sticker:** clip the sticker with `CurlCornerShape()`, draw the folded flap as a triangle filled `CurlShade → CurlLight` over the cut corner, and use a drop shadow that follows the outline.
- **BEEN stamp:** rotate it between -6° and -17°, draw with `BlendMode.Multiply`.
- **Reduced motion:** when the system's Remove animations setting is on, replace peel/stick with 150 ms linear fades (`SlapMotion.ReducedFadeMs`).

## Decisions and open items

- **Launcher icon:** a HELLO sticker with a curled corner, slapped on the concrete map next to the blue you-dot. That's the product in one image. The scribble stands in for a handwritten place name; the blue dot sits on the map, not the sticker, because blue only ever means *you*.
- **Dark theme is not designed.** `Theme.Slap` is light only and Dynamic Color is off on purpose (the inks carry meaning). Don't add `values-night` by inverting these colours; it needs its own design pass.
- **Map water** isn't in the palette, so the map style uses `concrete_deep` for it, to keep blue reserved for the user. Revisit if water ends up mattering in your cities.
- **Feature graphic** uses generic food words ("Taco window", "Bao buns"), not real places, so it doesn't imply real data.

## Provenance

Every file here was generated from `DESIGN.md` tokens and the icon symbols in `designs.html` by `source/gen.py` (vectors, values, fonts, Compose). `source/render.py` rendered the launcher PNGs and Play icon from those same vectors in headless Chrome, and `source/feature.py` rendered the feature graphic. Fonts come from the Google Fonts repository (SIL Open Font License). The resources compile cleanly with `aapt2` (build-tools 36). The theme and Kotlin files haven't been built against a project yet.
