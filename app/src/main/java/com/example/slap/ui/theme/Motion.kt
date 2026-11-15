package com.example.slap.ui.theme

import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.ui.unit.dp

/** Peel-and-slap. With system animations removed, use 150 ms linear fades and drop the chip tilt. */
object SlapMotion {
    val EaseOut = CubicBezierEasing(0.16f, 1f, 0.3f, 1f)
    val Overshoot = CubicBezierEasing(0.34f, 1.56f, 0.64f, 1f)

    // Peel: outgoing slaps rotate +18 deg, rise 40dp, scale to 0.9, fade.
    const val PeelMs = 320
    const val PeelRotation = 18f
    val PeelRise = 40.dp
    const val PeelScale = 0.9f

    // Stick: incoming slaps start at 1.25x and -8 deg with Lift shadow, largest first.
    const val StickMs = 460
    const val StickDelayMs = 140
    const val StickStaggerMs = 70
    const val StickStartScale = 1.25f
    const val StickStartRotation = -8f

    const val ChipTiltMs = 350
    const val ChipColorMs = 200
    const val ReducedFadeMs = 150
}

/** Soft, ink-tinted, downward-only shadows. Use Modifier.dropShadow / shadow with these values. */
object SlapElevation {
    val Sticker = 3.dp   // rest: 0 3 7 ink@26%
    val Lift = 10.dp     // hover, selected, hero: 0 10 22 ink@28%
    val Sheet = 3.dp     // upward: 0 -3 12 ink@14%
}

/** The three-step match ramp. Never add a fourth size; never size by anything else. */
object SlapSize {
    val Large = 156.dp
    val Medium = 122.dp
    val Small = 98.dp
    val Hero = 300.dp
    val PickCard = 312.dp
    val Curl = 26.dp
}

/** Tilt budget, degrees. Anything with a sentence on it stays within 1.5. */
object SlapTilt {
    const val MapMax = 6f
    const val CardMax = 1.5f
    const val Card = 0.8f
    const val Hero = -3f
    const val MoodSelected = -2.5f
}
