// SINH TỰ ĐỘNG bởi `uid tokens export --to compose` — đừng sửa tay.
package dev.uid.tokens

import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp

val UidLightColors = lightColorScheme(
    primary = Color(0xFF0B6E68),
    onPrimary = Color(0xFFFFFFFF),
    secondary = Color(0xFFE6F0EF),
    onSecondary = Color(0xFF0F2A2E),
    background = Color(0xFFF6FAFA),
    onBackground = Color(0xFF0F2A2E),
    surface = Color(0xFFFFFFFF),
    onSurface = Color(0xFF0F2A2E),
    surfaceVariant = Color(0xFFFFFFFF),
    onSurfaceVariant = Color(0xFF44605F),
    outline = Color(0xFFD5E4E3),
    error = Color(0xFFDC2626),
    onError = Color(0xFFFFFFFF),
)

val UidDarkColors = darkColorScheme(
    primary = Color(0xFF4FD1C5),
    onPrimary = Color(0xFF0B1716),
    secondary = Color(0xFF1B3331),
    onSecondary = Color(0xFFE8F3F2),
    background = Color(0xFF0B1716),
    onBackground = Color(0xFFE8F3F2),
    surface = Color(0xFF10201F),
    onSurface = Color(0xFFE8F3F2),
    surfaceVariant = Color(0xFF152A28),
    onSurfaceVariant = Color(0xFFA6C0BE),
    outline = Color(0xFF24403E),
    error = Color(0xFFF87171),
    onError = Color(0xFF0B1716),
)

/** Màu semantic đầy đủ. Dùng: `val c = if (isSystemInDarkTheme()) UidColor.Dark else UidColor.Light` */
class UidColorSet(
    val bgDefault: Color,
    val bgSubtle: Color,
    val bgInverse: Color,
    val surfaceDefault: Color,
    val surfaceRaised: Color,
    val surfaceSunken: Color,
    val surfaceOverlay: Color,
    val textDefault: Color,
    val textMuted: Color,
    val textSubtle: Color,
    val textLink: Color,
    val textInverse: Color,
    val borderSubtle: Color,
    val borderDefault: Color,
    val borderStrong: Color,
    val actionPrimary: Color,
    val actionPrimaryHover: Color,
    val actionOnPrimary: Color,
    val actionSecondary: Color,
    val actionOnSecondary: Color,
    val actionDanger: Color,
    val actionOnDanger: Color,
    val statusSuccess: Color,
    val statusSuccessBg: Color,
    val statusSuccessText: Color,
    val statusWarning: Color,
    val statusWarningBg: Color,
    val statusWarningText: Color,
    val statusDanger: Color,
    val statusDangerBg: Color,
    val statusDangerText: Color,
    val statusInfo: Color,
    val statusInfoBg: Color,
    val statusInfoText: Color,
    val focusRing: Color,
    val overlayScrim: Color,
    val data1: Color,
    val data2: Color,
    val data3: Color,
    val data4: Color,
    val data5: Color,
    val data6: Color,
)

object UidColor {
    val Light = UidColorSet(
        bgDefault = Color(0xFFF6FAFA),
        bgSubtle = Color(0xFFEDF4F4),
        bgInverse = Color(0xFF0F2A2E),
        surfaceDefault = Color(0xFFFFFFFF),
        surfaceRaised = Color(0xFFFFFFFF),
        surfaceSunken = Color(0xFFEBF3F3),
        surfaceOverlay = Color(0xFFFFFFFF),
        textDefault = Color(0xFF0F2A2E),
        textMuted = Color(0xFF44605F),
        textSubtle = Color(0xFF4F6A69),
        textLink = Color(0xFF0B6E68),
        textInverse = Color(0xFFF6FAFA),
        borderSubtle = Color(0xFFE2EDED),
        borderDefault = Color(0xFFD5E4E3),
        borderStrong = Color(0xFF6D8A89),
        actionPrimary = Color(0xFF0B6E68),
        actionPrimaryHover = Color(0xFF085853),
        actionOnPrimary = Color(0xFFFFFFFF),
        actionSecondary = Color(0xFFE6F0EF),
        actionOnSecondary = Color(0xFF0F2A2E),
        actionDanger = Color(0xFFDC2626),
        actionOnDanger = Color(0xFFFFFFFF),
        statusSuccess = Color(0xFF16A34A),
        statusSuccessBg = Color(0xFFF0FDF4),
        statusSuccessText = Color(0xFF166534),
        statusWarning = Color(0xFFD97706),
        statusWarningBg = Color(0xFFFFFBEB),
        statusWarningText = Color(0xFF92400E),
        statusDanger = Color(0xFFDC2626),
        statusDangerBg = Color(0xFFFEF2F2),
        statusDangerText = Color(0xFF991B1B),
        statusInfo = Color(0xFF2563EB),
        statusInfoBg = Color(0xFFEFF6FF),
        statusInfoText = Color(0xFF1E40AF),
        focusRing = Color(0xFF0B6E68),
        overlayScrim = Color(0x990F172A),
        data1 = Color(0xFF2563EB),
        data2 = Color(0xFF0D9488),
        data3 = Color(0xFFD97706),
        data4 = Color(0xFFDB2777),
        data5 = Color(0xFF7C3AED),
        data6 = Color(0xFF4D7C0F),
    )
    val Dark = UidColorSet(
        bgDefault = Color(0xFF0B1716),
        bgSubtle = Color(0xFF0F1D1C),
        bgInverse = Color(0xFFE8F3F2),
        surfaceDefault = Color(0xFF10201F),
        surfaceRaised = Color(0xFF152A28),
        surfaceSunken = Color(0xFF071110),
        surfaceOverlay = Color(0xFF152A28),
        textDefault = Color(0xFFE8F3F2),
        textMuted = Color(0xFFA6C0BE),
        textSubtle = Color(0xFF8EAAA8),
        textLink = Color(0xFF7FE0D7),
        textInverse = Color(0xFF0B1716),
        borderSubtle = Color(0xFF1B3331),
        borderDefault = Color(0xFF24403E),
        borderStrong = Color(0xFF5F807E),
        actionPrimary = Color(0xFF4FD1C5),
        actionPrimaryHover = Color(0xFF7FE0D7),
        actionOnPrimary = Color(0xFF0B1716),
        actionSecondary = Color(0xFF1B3331),
        actionOnSecondary = Color(0xFFE8F3F2),
        actionDanger = Color(0xFFF87171),
        actionOnDanger = Color(0xFF0B0D12),
        statusSuccess = Color(0xFF4ADE80),
        statusSuccessBg = Color(0xFF052E16),
        statusSuccessText = Color(0xFF86EFAC),
        statusWarning = Color(0xFFFBBF24),
        statusWarningBg = Color(0xFF451A03),
        statusWarningText = Color(0xFFFDE68A),
        statusDanger = Color(0xFFF87171),
        statusDangerBg = Color(0xFF450A0A),
        statusDangerText = Color(0xFFFCA5A5),
        statusInfo = Color(0xFF60A5FA),
        statusInfoBg = Color(0xFF172554),
        statusInfoText = Color(0xFF93C5FD),
        focusRing = Color(0xFF4FD1C5),
        overlayScrim = Color(0xB3000000),
        data1 = Color(0xFF60A5FA),
        data2 = Color(0xFF2DD4BF),
        data3 = Color(0xFFFBBF24),
        data4 = Color(0xFFF472B6),
        data5 = Color(0xFFA78BFA),
        data6 = Color(0xFFA3E635),
    )
}

object UidSpace {
    val sPx = 1.dp
    val s0 = 0.dp
    val s1 = 4.dp
    val s2 = 8.dp
    val s3 = 12.dp
    val s4 = 16.dp
    val s5 = 20.dp
    val s6 = 24.dp
    val s8 = 32.dp
    val s10 = 40.dp
    val s12 = 48.dp
    val s16 = 64.dp
    val s20 = 80.dp
    val s24 = 96.dp
    val s32 = 128.dp
}

object UidRadius {
    val none = 0.dp
    val xs = 2.dp
    val sm = 6.dp
    val md = 10.dp
    val lg = 14.dp
    val xl = 20.dp
    val xl2 = 24.dp
    val pill = 9999.dp
}

object UidMotion {
    const val instantMs = 50
    const val fastMs = 120
    const val baseMs = 200
    const val moderateMs = 300
    const val slowMs = 450
    const val slowerMs = 700
    const val revealMs = 800
}
