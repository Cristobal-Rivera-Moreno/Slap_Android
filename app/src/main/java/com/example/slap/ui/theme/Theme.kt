package com.example.slap.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider

/** Light only for now. Dynamic Color is deliberately off: the inks carry meaning. */
@Composable
fun SlapTheme(content: @Composable () -> Unit) {
    CompositionLocalProvider(LocalSlapType provides SlapExtraType()) {
        MaterialTheme(
            colorScheme = SlapLightColorScheme,
            typography = SlapTypography,
            shapes = SlapShapes,
            content = content,
        )
    }
}

object Slap {
    val type: SlapExtraType
        @Composable get() = LocalSlapType.current
}
