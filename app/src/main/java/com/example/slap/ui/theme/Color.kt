package com.example.slap.ui.theme

import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color

/** Slap palette. One job per ink: red is HELLO and BEEN, yellow is selection, blue is you. */
object SlapColors {
    /** HELLO band, selected default mood (Hungry), BEEN stamp, closing/closed hours */
    val Hello = Color(0xFFD02A23)
    /** pressed state of HELLO surfaces */
    val HelloDeep = Color(0xFFA8201A)
    /** selection only: nav indicator, BEST MATCH, tonal Save, notes. Always ink text */
    val Hi = Color(0xFFF3E14A)
    /** you only: you-dot, avatar, focus ring. Never a place */
    val Postal = Color(0xFF2B56CC)
    /** Chill mood band */
    val Chill = Color(0xFF2F7A4A)
    /** Night out mood band */
    val Night = Color(0xFF55308A)
    /** primary text, primary buttons, selected outline, Wander mood band */
    val Ink = Color(0xFF16161A)
    /** secondary text, distances, struck-through closed names */
    val InkSoft = Color(0xFF4A4842)
    /** placeholder, closed sticker band */
    val InkMute = Color(0xFF6E6B63)
    /** every sticker, card, sheet, search bar, floating control */
    val Stock = Color(0xFFFFFEF7)
    /** closed sticker body */
    val StockFaded = Color(0xFFEDEBE4)
    /** navigation bar */
    val Shell = Color(0xFFEFECE4)
    /** map road strokes */
    val Street = Color(0xFFE7E4DD)
    /** map ground, Been/Me backgrounds */
    val Concrete = Color(0xFFD3CFC6)
    /** fact-strip hairlines */
    val ConcreteDeep = Color(0xFFBDB8AD)
    /** map green space */
    val Park = Color(0xFFBEC5AC)
    /** street names on the map */
    val StreetLabel = Color(0xFF8C887F)
    /** closing-soon curl, shaded end */
    val CurlShade = Color(0xFFCFC6AF)
    /** closing-soon curl, lit end */
    val CurlLight = Color(0xFFEFE9DA)

    val YouHalo = Color(0x2E2B56CC)
    val Scrim = Color(0x7316161A)
}

/** A mood owns its band ink: chip fill when selected, every slap band in its layer, stamped history rows. */
enum class Mood(val label: String, val ink: Color) {
    Hungry("Hungry", SlapColors.Hello),
    Chill("Chill", SlapColors.Chill),
    Wander("Wander", SlapColors.Ink),
    NightOut("Night out", SlapColors.Night),
}

/** Material 3 roles. Light only: the dark theme is an open decision; do not derive it by inversion. */
val SlapLightColorScheme = lightColorScheme(
    primary = SlapColors.Ink,
    onPrimary = SlapColors.Stock,
    primaryContainer = SlapColors.Hello,
    onPrimaryContainer = SlapColors.Stock,
    inversePrimary = SlapColors.Hi,
    secondary = SlapColors.InkSoft,
    onSecondary = SlapColors.Stock,
    secondaryContainer = SlapColors.Hi,        // nav indicator, tonal Save button
    onSecondaryContainer = SlapColors.Ink,
    tertiary = SlapColors.Postal,              // you: avatar, location
    onTertiary = SlapColors.Stock,
    tertiaryContainer = Color(0xFFD5DDF5),
    onTertiaryContainer = SlapColors.Ink,
    error = SlapColors.Hello,
    onError = SlapColors.Stock,
    background = SlapColors.Concrete,
    onBackground = SlapColors.Ink,
    surface = SlapColors.Stock,
    onSurface = SlapColors.Ink,
    surfaceVariant = SlapColors.StockFaded,
    onSurfaceVariant = SlapColors.InkSoft,
    surfaceTint = SlapColors.Stock,            // neutralises tonal tint: depth is shadow, not hue
    inverseSurface = SlapColors.Ink,
    inverseOnSurface = SlapColors.Stock,
    outline = SlapColors.InkMute,
    outlineVariant = SlapColors.ConcreteDeep,
    scrim = SlapColors.Ink,
    surfaceBright = SlapColors.Stock,
    surfaceDim = SlapColors.Concrete,
    surfaceContainerLowest = Color.White,
    surfaceContainerLow = SlapColors.Stock,    // bottom sheets
    surfaceContainer = SlapColors.Shell,       // navigation bar
    surfaceContainerHigh = SlapColors.StockFaded,
    surfaceContainerHighest = SlapColors.Street,
)
