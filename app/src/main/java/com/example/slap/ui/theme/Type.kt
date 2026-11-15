package com.example.slap.ui.theme

import androidx.compose.material3.Typography
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.em
import androidx.compose.ui.unit.sp
import com.example.slap.R

// Condensed widths are baked into static instances, so they work on every API level.
// Uppercase is applied at call sites (text.uppercase()) for Display, MoodWord, Headline, Title, Band.
val ArchivoDisplay = FontFamily(Font(R.font.archivo_display_black, FontWeight.Black))   // width 68
val ArchivoMood = FontFamily(Font(R.font.archivo_mood_black, FontWeight.Black))         // width 72
val ArchivoHeadline = FontFamily(Font(R.font.archivo_headline_black, FontWeight.Black)) // width 78
val Archivo = FontFamily(
    Font(R.font.archivo_regular, FontWeight.Normal),
    Font(R.font.archivo_semibold, FontWeight.SemiBold),
    Font(R.font.archivo_bold, FontWeight.Bold),
    Font(R.font.archivo_extrabold, FontWeight.ExtraBold),
)
/** The marker hand. Place names only: never headings, buttons, moods or body. */
val Kalam = FontFamily(Font(R.font.kalam_bold, FontWeight.Bold))

val SlapTypography = Typography(
    displayLarge = TextStyle(fontFamily = ArchivoDisplay, fontWeight = FontWeight.Black, fontSize = 56.sp, lineHeight = 50.sp, letterSpacing = -0.02.em),
    displayMedium = TextStyle(fontFamily = ArchivoDisplay, fontWeight = FontWeight.Black, fontSize = 46.sp, lineHeight = 46.sp, letterSpacing = -0.01.em),   // mood word, picker
    displaySmall = TextStyle(fontFamily = ArchivoMood, fontWeight = FontWeight.Black, fontSize = 28.sp, lineHeight = 28.sp, letterSpacing = -0.01.em),       // mood word, chips
    headlineLarge = TextStyle(fontFamily = ArchivoHeadline, fontWeight = FontWeight.Black, fontSize = 24.sp, lineHeight = 26.sp, letterSpacing = -0.005.em),
    headlineMedium = TextStyle(fontFamily = ArchivoHeadline, fontWeight = FontWeight.Black, fontSize = 22.sp, lineHeight = 24.sp, letterSpacing = -0.005.em),
    headlineSmall = TextStyle(fontFamily = ArchivoHeadline, fontWeight = FontWeight.Black, fontSize = 22.sp, lineHeight = 24.sp, letterSpacing = -0.005.em),
    titleLarge = TextStyle(fontFamily = ArchivoHeadline, fontWeight = FontWeight.Black, fontSize = 15.sp, lineHeight = 20.sp, letterSpacing = 0.02.em),      // section heads
    titleMedium = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.ExtraBold, fontSize = 14.sp, lineHeight = 20.sp, letterSpacing = 0.em),   // tabs
    titleSmall = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.Bold, fontSize = 14.sp, lineHeight = 20.sp, letterSpacing = 0.em),
    bodyLarge = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.Normal, fontSize = 16.sp, lineHeight = 24.sp, letterSpacing = 0.em),
    bodyMedium = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.Normal, fontSize = 14.sp, lineHeight = 20.sp, letterSpacing = 0.em),
    bodySmall = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.Normal, fontSize = 13.sp, lineHeight = 18.sp, letterSpacing = 0.em),
    labelLarge = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.Bold, fontSize = 14.sp, lineHeight = 20.sp, letterSpacing = 0.em),        // buttons
    labelMedium = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.SemiBold, fontSize = 12.sp, lineHeight = 16.sp, letterSpacing = 0.em, fontFeatureSettings = "tnum"), // nav labels, meta
    labelSmall = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.ExtraBold, fontSize = 11.sp, lineHeight = 14.sp, letterSpacing = 0.08.em),   // sticker band
)

/** Styles outside the Material scale. */
@Immutable
data class SlapExtraType(
    val label: TextStyle = TextStyle(fontFamily = Archivo, fontWeight = FontWeight.SemiBold, fontSize = 13.sp, lineHeight = 18.sp, letterSpacing = 0.em, fontFeatureSettings = "tnum"),
    val placeHero: TextStyle = TextStyle(fontFamily = Kalam, fontWeight = FontWeight.Bold, fontSize = 46.sp, lineHeight = 44.sp, letterSpacing = 0.em),
    val placeName: TextStyle = TextStyle(fontFamily = Kalam, fontWeight = FontWeight.Bold, fontSize = 31.sp, lineHeight = 31.sp, letterSpacing = 0.em),
    val placeSlapLarge: TextStyle = TextStyle(fontFamily = Kalam, fontWeight = FontWeight.Bold, fontSize = 30.sp, lineHeight = 30.sp, letterSpacing = 0.em),
    val placeSlapMedium: TextStyle = TextStyle(fontFamily = Kalam, fontWeight = FontWeight.Bold, fontSize = 22.sp, lineHeight = 22.sp, letterSpacing = 0.em),
    val placeSlapSmall: TextStyle = TextStyle(fontFamily = Kalam, fontWeight = FontWeight.Bold, fontSize = 17.sp, lineHeight = 17.sp, letterSpacing = 0.em),
    val placeList: TextStyle = TextStyle(fontFamily = Kalam, fontWeight = FontWeight.Bold, fontSize = 22.sp, lineHeight = 22.sp, letterSpacing = 0.em),
    val stamp: TextStyle = TextStyle(fontFamily = ArchivoDisplay, fontWeight = FontWeight.Black, fontSize = 17.sp, lineHeight = 17.sp, letterSpacing = 0.02.em),
)

val LocalSlapType = staticCompositionLocalOf { SlapExtraType() }
