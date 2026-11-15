package com.example.slap.ui.theme

import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Shapes
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Outline
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp

val SlapShapes = Shapes(
    extraSmall = RoundedCornerShape(3.dp),  // stickers, cards, label chips
    small = RoundedCornerShape(4.dp),       // mood chips, notes
    medium = RoundedCornerShape(8.dp),      // filter chips
    large = RoundedCornerShape(16.dp),      // FAB, nav indicator
    extraLarge = RoundedCornerShape(28.dp), // sheet tops
)

object SlapShape {
    val Sticker = RoundedCornerShape(3.dp)
    val Stamp = RoundedCornerShape(6.dp)
    val SheetTop = RoundedCornerShape(topStart = 28.dp, topEnd = 28.dp)
}

/**
 * Closing-soon sticker: the bottom-right corner is cut away. Draw the folded flap
 * (a triangle filled with SlapColors.CurlShade -> CurlLight) over the cut, and swap the
 * Sticker shadow for a drop shadow that follows this outline.
 */
class CurlCornerShape(private val curl: Dp = 26.dp, private val corner: Dp = 3.dp) : Shape {
    override fun createOutline(size: Size, layoutDirection: LayoutDirection, density: Density): Outline {
        val c = with(density) { curl.toPx() }
        val r = with(density) { corner.toPx() }
        val p = Path().apply {
            moveTo(r, 0f)
            lineTo(size.width - r, 0f)
            quadraticTo(size.width, 0f, size.width, r)
            lineTo(size.width, size.height - c)
            lineTo(size.width - c, size.height)
            lineTo(r, size.height)
            quadraticTo(0f, size.height, 0f, size.height - r)
            lineTo(0f, r)
            quadraticTo(0f, 0f, r, 0f)
            close()
        }
        return Outline.Generic(p)
    }
}
