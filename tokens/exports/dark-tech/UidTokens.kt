// SINH TỰ ĐỘNG bởi `uid tokens export --to compose` — đừng sửa tay.
package dev.uid.tokens

import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp

val UidLightColors = lightColorScheme(
    primary = Color(0xFF0B0B0C),
    onPrimary = Color(0xFFFFFFFF),
    secondary = Color(0xFFF2F2F0),
    onSecondary = Color(0xFF0B0B0C),
    background = Color(0xFFFBFBFA),
    onBackground = Color(0xFF0B0B0C),
    surface = Color(0xFFFFFFFF),
    onSurface = Color(0xFF0B0B0C),
    surfaceVariant = Color(0xFFFFFFFF),
    onSurfaceVariant = Color(0xFF52525B),
    outline = Color(0xFFE4E4E7),
    error = Color(0xFFDC2626),
    onError = Color(0xFFFFFFFF),
)

val UidDarkColors = darkColorScheme(
    primary = Color(0xFF7FD6B8),
    onPrimary = Color(0xFF0B1512),
    secondary = Color(0xFF24252A),
    onSecondary = Color(0xFFFAFAFA),
    background = Color(0xFF111214),
    onBackground = Color(0xFFE9E9EC),
    surface = Color(0xFF18191C),
    onSurface = Color(0xFFE9E9EC),
    surfaceVariant = Color(0xFF1F2024),
    onSurfaceVariant = Color(0xFFA1A1AA),
    outline = Color(0xFF2E3036),
    error = Color(0xFFF87171),
    onError = Color(0xFF0B1512),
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
        bgDefault = Color(0xFFFBFBFA),
        bgSubtle = Color(0xFFF4F4F3),
        bgInverse = Color(0xFF0B0B0C),
        surfaceDefault = Color(0xFFFFFFFF),
        surfaceRaised = Color(0xFFFFFFFF),
        surfaceSunken = Color(0xFFF2F2F0),
        surfaceOverlay = Color(0xFFFFFFFF),
        textDefault = Color(0xFF0B0B0C),
        textMuted = Color(0xFF52525B),
        textSubtle = Color(0xFF5F5F67),
        textLink = Color(0xFF0D6E5A),
        textInverse = Color(0xFFFBFBFA),
        borderSubtle = Color(0xFFECECEC),
        borderDefault = Color(0xFFE4E4E7),
        borderStrong = Color(0xFF71717A),
        actionPrimary = Color(0xFF0B0B0C),
        actionPrimaryHover = Color(0xFF27272A),
        actionOnPrimary = Color(0xFFFFFFFF),
        actionSecondary = Color(0xFFF2F2F0),
        actionOnSecondary = Color(0xFF0B0B0C),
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
        focusRing = Color(0xFF0D6E5A),
        overlayScrim = Color(0x990F172A),
        data1 = Color(0xFF2563EB),
        data2 = Color(0xFF0D9488),
        data3 = Color(0xFFD97706),
        data4 = Color(0xFFDB2777),
        data5 = Color(0xFF7C3AED),
        data6 = Color(0xFF4D7C0F),
    )
    val Dark = UidColorSet(
        bgDefault = Color(0xFF111214),
        bgSubtle = Color(0xFF15161A),
        bgInverse = Color(0xFFFAFAFA),
        surfaceDefault = Color(0xFF18191C),
        surfaceRaised = Color(0xFF1F2024),
        surfaceSunken = Color(0xFF0D0E10),
        surfaceOverlay = Color(0xFF1F2024),
        textDefault = Color(0xFFE9E9EC),
        textMuted = Color(0xFFA1A1AA),
        textSubtle = Color(0xFF8E8E97),
        textLink = Color(0xFF7FD6B8),
        textInverse = Color(0xFF09090B),
        borderSubtle = Color(0xFF24252A),
        borderDefault = Color(0xFF2E3036),
        borderStrong = Color(0xFF71717A),
        actionPrimary = Color(0xFF7FD6B8),
        actionPrimaryHover = Color(0xFF9BE2C9),
        actionOnPrimary = Color(0xFF0B1512),
        actionSecondary = Color(0xFF24252A),
        actionOnSecondary = Color(0xFFFAFAFA),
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
        focusRing = Color(0xFF7FD6B8),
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
    val sm = 4.dp
    val md = 6.dp
    val lg = 8.dp
    val xl = 12.dp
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
