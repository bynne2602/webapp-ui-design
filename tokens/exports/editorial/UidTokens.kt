// SINH TỰ ĐỘNG bởi `uid tokens export --to compose` — đừng sửa tay.
package dev.uid.tokens

import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp

val UidLightColors = lightColorScheme(
    primary = Color(0xFF1A1A1A),
    onPrimary = Color(0xFFFFFFFF),
    secondary = Color(0xFFEFEAE0),
    onSecondary = Color(0xFF1A1A1A),
    background = Color(0xFFFAF8F3),
    onBackground = Color(0xFF1A1A1A),
    surface = Color(0xFFFFFFFF),
    onSurface = Color(0xFF1A1A1A),
    surfaceVariant = Color(0xFFFFFFFF),
    onSurfaceVariant = Color(0xFF555048),
    outline = Color(0xFFE2DDD2),
    error = Color(0xFFDC2626),
    onError = Color(0xFFFFFFFF),
)

val UidDarkColors = darkColorScheme(
    primary = Color(0xFFF1ECE2),
    onPrimary = Color(0xFF15130F),
    secondary = Color(0xFF2C2720),
    onSecondary = Color(0xFFF1ECE2),
    background = Color(0xFF15130F),
    onBackground = Color(0xFFF1ECE2),
    surface = Color(0xFF1D1A15),
    onSurface = Color(0xFFF1ECE2),
    surfaceVariant = Color(0xFF24201A),
    onSurfaceVariant = Color(0xFFB8B0A2),
    outline = Color(0xFF3A342B),
    error = Color(0xFFF87171),
    onError = Color(0xFF15130F),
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
        bgDefault = Color(0xFFFAF8F3),
        bgSubtle = Color(0xFFF3EFE7),
        bgInverse = Color(0xFF1A1A1A),
        surfaceDefault = Color(0xFFFFFFFF),
        surfaceRaised = Color(0xFFFFFFFF),
        surfaceSunken = Color(0xFFF1EDE4),
        surfaceOverlay = Color(0xFFFFFFFF),
        textDefault = Color(0xFF1A1A1A),
        textMuted = Color(0xFF555048),
        textSubtle = Color(0xFF625C52),
        textLink = Color(0xFF8A2B0E),
        textInverse = Color(0xFFFAF8F3),
        borderSubtle = Color(0xFFEBE6DC),
        borderDefault = Color(0xFFE2DDD2),
        borderStrong = Color(0xFF8C8577),
        actionPrimary = Color(0xFF1A1A1A),
        actionPrimaryHover = Color(0xFF333333),
        actionOnPrimary = Color(0xFFFFFFFF),
        actionSecondary = Color(0xFFEFEAE0),
        actionOnSecondary = Color(0xFF1A1A1A),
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
        focusRing = Color(0xFF8A2B0E),
        overlayScrim = Color(0x990F172A),
        data1 = Color(0xFF2563EB),
        data2 = Color(0xFF0D9488),
        data3 = Color(0xFFD97706),
        data4 = Color(0xFFDB2777),
        data5 = Color(0xFF7C3AED),
        data6 = Color(0xFF4D7C0F),
    )
    val Dark = UidColorSet(
        bgDefault = Color(0xFF15130F),
        bgSubtle = Color(0xFF1B1814),
        bgInverse = Color(0xFFF1ECE2),
        surfaceDefault = Color(0xFF1D1A15),
        surfaceRaised = Color(0xFF24201A),
        surfaceSunken = Color(0xFF100E0B),
        surfaceOverlay = Color(0xFF24201A),
        textDefault = Color(0xFFF1ECE2),
        textMuted = Color(0xFFB8B0A2),
        textSubtle = Color(0xFFA29A8C),
        textLink = Color(0xFFF0A07F),
        textInverse = Color(0xFF15130F),
        borderSubtle = Color(0xFF2C2720),
        borderDefault = Color(0xFF3A342B),
        borderStrong = Color(0xFF7A7264),
        actionPrimary = Color(0xFFF1ECE2),
        actionPrimaryHover = Color(0xFFFFFFFF),
        actionOnPrimary = Color(0xFF15130F),
        actionSecondary = Color(0xFF2C2720),
        actionOnSecondary = Color(0xFFF1ECE2),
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
        focusRing = Color(0xFFF0A07F),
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
    val sm = 2.dp
    val md = 4.dp
    val lg = 6.dp
    val xl = 8.dp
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
