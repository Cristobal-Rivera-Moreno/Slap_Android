# Slap

Android app that recommends nearby places by mood, shown as stickers slapped onto a map.

## Stack

- Kotlin, Jetpack Compose, Material 3
- minSdk 24, targetSdk 37

## Design system

The Slap design kit lives in the app resources:

- `app/src/main/res/`: colors, type styles, dimens, icons, fonts, launcher icon, map style
- `app/src/main/java/com/example/slap/ui/theme/`: Compose theme (`SlapTheme`, colors, type, shapes, motion)
- `design-assets/`: SVG sources, Play Store images, original fonts and generator scripts (see its `README.md`)

Light theme only; the dark theme is still an open design decision.

## Build

```sh
./gradlew :app:assembleDebug
```

## Licenses

Archivo and Kalam fonts are under the SIL Open Font License (see `app/src/main/assets/licenses/`).
