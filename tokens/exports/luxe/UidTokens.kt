// SINH TỰ ĐỘNG bởi `uid tokens export --to compose` — đừng sửa tay.
package dev.uid.tokens

import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp

val UidLightColors = lightColorScheme(
    primary = Color(0xFF141414),
    onPrimary = Color(0xFFF7F5F0),
    secondary = Color(0xFFEBE6DB),
    onSecondary = Color(0xFF141414),
    background = Color(0xFFF7F5F0),
    onBackground = Color(0xFF141414),
    surface = Color(0xFFFFFEFB),
    onSurface = Color(0xFF141414),
    surfaceVariant = Color(0xFFFFFEFB),
    onSurfaceVariant = Color(0xFF4D4A44),
    outline = Color(0xFFDCD6C8),
    error = Color(0xFFDC2626),
    onError = Color(0xFFF7F5F0),
)

val UidDarkColors = darkColorScheme(
    primary = Color(0xFFD8C59A),
    onPrimary = Color(0xFF0E0D0B),
    secondary = Color(0xFF25221C),
    onSecondary = Color(0xFFF3EFE6),
    background = Color(0xFF0E0D0B),
    onBackground = Color(0xFFF3EFE6),
    surface = Color(0xFF161411),
    onSurface = Color(0xFFF3EFE6),
    surfaceVariant = Color(0xFF1D1A16),
    onSurfaceVariant = Color(0xFFBDB5A5),
    outline = Color(0xFF2F2B24),
    error = Color(0xFFF87171),
    onError = Color(0xFF0E0D0B),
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
        bgDefault = Color(0xFFF7F5F0),
        bgSubtle = Color(0xFFEFEBE3),
        bgInverse = Color(0xFF141414),
        surfaceDefault = Color(0xFFFFFEFB),
        surfaceRaised = Color(0xFFFFFEFB),
        surfaceSunken = Color(0xFFEEEAE1),
        surfaceOverlay = Color(0xFFFFFEFB),
        textDefault = Color(0xFF141414),
        textMuted = Color(0xFF4D4A44),
        textSubtle = Color(0xFF5A564F),
        textLink = Color(0xFF7A5C2E),
        textInverse = Color(0xFFF7F5F0),
        borderSubtle = Color(0xFFE6E1D6),
        borderDefault = Color(0xFFDCD6C8),
        borderStrong = Color(0xFF8A8478),
        actionPrimary = Color(0xFF141414),
        actionPrimaryHover = Color(0xFF2B2B2B),
        actionOnPrimary = Color(0xFFF7F5F0),
        actionSecondary = Color(0xFFEBE6DB),
        actionOnSecondary = Color(0xFF141414),
        actionDanger = Color(0xFFDC2626),
        actionOnDanger = Color(0xFFFFFFFF),
        statusSuccess = Color(0xFF16A34A),
        statusSuccessBg = Color(0xFFF0FDF4),
        statusSuccessText = Color(0xFF166534),
        statusWarning = Color(0xFFB45309),
        statusWarningBg = Color(0xFFFFFBEB),
        statusWarningText = Color(0xFF92400E),
        statusDanger = Color(0xFFDC2626),
        statusDangerBg = Color(0xFFFEF2F2),
        statusDangerText = Color(0xFF991B1B),
        statusInfo = Color(0xFF2563EB),
        statusInfoBg = Color(0xFFEFF6FF),
        statusInfoText = Color(0xFF1E40AF),
        focusRing = Color(0xFF7A5C2E),
        overlayScrim = Color(0x990F172A),
        data1 = Color(0xFF2563EB),
        data2 = Color(0xFF0D9488),
        data3 = Color(0xFFD97706),
        data4 = Color(0xFFDB2777),
        data5 = Color(0xFF7C3AED),
        data6 = Color(0xFF4D7C0F),
    )
    val Dark = UidColorSet(
        bgDefault = Color(0xFF0E0D0B),
        bgSubtle = Color(0xFF131210),
        bgInverse = Color(0xFFF3EFE6),
        surfaceDefault = Color(0xFF161411),
        surfaceRaised = Color(0xFF1D1A16),
        surfaceSunken = Color(0xFF090807),
        surfaceOverlay = Color(0xFF1D1A16),
        textDefault = Color(0xFFF3EFE6),
        textMuted = Color(0xFFBDB5A5),
        textSubtle = Color(0xFFA39B8B),
        textLink = Color(0xFFD8C59A),
        textInverse = Color(0xFF0E0D0B),
        borderSubtle = Color(0xFF25221C),
        borderDefault = Color(0xFF2F2B24),
        borderStrong = Color(0xFF7D7567),
        actionPrimary = Color(0xFFD8C59A),
        actionPrimaryHover = Color(0xFFE6D7B4),
        actionOnPrimary = Color(0xFF0E0D0B),
        actionSecondary = Color(0xFF25221C),
        actionOnSecondary = Color(0xFFF3EFE6),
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
        focusRing = Color(0xFFD8C59A),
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
    val sm = 0.dp
    val md = 2.dp
    val lg = 2.dp
    val xl = 4.dp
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
