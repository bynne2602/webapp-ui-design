// SINH TỰ ĐỘNG bởi `uid tokens export --to compose` — đừng sửa tay.
package dev.uid.tokens

import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp

val UidLightColors = lightColorScheme(
    primary = Color(0xFF1E40AF),
    onPrimary = Color(0xFFFFFFFF),
    secondary = Color(0xFFF1F5F9),
    onSecondary = Color(0xFF0F172A),
    background = Color(0xFFF8FAFC),
    onBackground = Color(0xFF0F172A),
    surface = Color(0xFFFFFFFF),
    onSurface = Color(0xFF0F172A),
    surfaceVariant = Color(0xFFFFFFFF),
    onSurfaceVariant = Color(0xFF475569),
    outline = Color(0xFFCBD5E1),
    error = Color(0xFFDC2626),
    onError = Color(0xFFFFFFFF),
)

val UidDarkColors = darkColorScheme(
    primary = Color(0xFF60A5FA),
    onPrimary = Color(0xFF0B0D12),
    secondary = Color(0xFF1F2430),
    onSecondary = Color(0xFFF1F5F9),
    background = Color(0xFF0B0D12),
    onBackground = Color(0xFFF1F5F9),
    surface = Color(0xFF12151C),
    onSurface = Color(0xFFF1F5F9),
    surfaceVariant = Color(0xFF1A1E27),
    onSurfaceVariant = Color(0xFF94A3B8),
    outline = Color(0xFF2A3040),
    error = Color(0xFFF87171),
    onError = Color(0xFF0B0D12),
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
    val financeGain: Color,
    val financeLoss: Color,
    val financeReference: Color,
    val financeCeiling: Color,
    val financeFloor: Color,
)

object UidColor {
    val Light = UidColorSet(
        bgDefault = Color(0xFFF8FAFC),
        bgSubtle = Color(0xFFF1F5F9),
        bgInverse = Color(0xFF0F172A),
        surfaceDefault = Color(0xFFFFFFFF),
        surfaceRaised = Color(0xFFFFFFFF),
        surfaceSunken = Color(0xFFF1F5F9),
        surfaceOverlay = Color(0xFFFFFFFF),
        textDefault = Color(0xFF0F172A),
        textMuted = Color(0xFF475569),
        textSubtle = Color(0xFF586577),
        textLink = Color(0xFF1E40AF),
        textInverse = Color(0xFFF8FAFC),
        borderSubtle = Color(0xFFE2E8F0),
        borderDefault = Color(0xFFCBD5E1),
        borderStrong = Color(0xFF64748B),
        actionPrimary = Color(0xFF1E40AF),
        actionPrimaryHover = Color(0xFF1E3A8A),
        actionOnPrimary = Color(0xFFFFFFFF),
        actionSecondary = Color(0xFFF1F5F9),
        actionOnSecondary = Color(0xFF0F172A),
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
        focusRing = Color(0xFF1D4ED8),
        overlayScrim = Color(0x990F172A),
        data1 = Color(0xFF2563EB),
        data2 = Color(0xFF0D9488),
        data3 = Color(0xFFD97706),
        data4 = Color(0xFFDB2777),
        data5 = Color(0xFF7C3AED),
        data6 = Color(0xFF4D7C0F),
        financeGain = Color(0xFF15803D),
        financeLoss = Color(0xFFB91C1C),
        financeReference = Color(0xFFB45309),
        financeCeiling = Color(0xFF6D28D9),
        financeFloor = Color(0xFF0F766E),
    )
    val Dark = UidColorSet(
        bgDefault = Color(0xFF0B0D12),
        bgSubtle = Color(0xFF0F172A),
        bgInverse = Color(0xFFF8FAFC),
        surfaceDefault = Color(0xFF12151C),
        surfaceRaised = Color(0xFF1A1E27),
        surfaceSunken = Color(0xFF07080B),
        surfaceOverlay = Color(0xFF1A1E27),
        textDefault = Color(0xFFF1F5F9),
        textMuted = Color(0xFF94A3B8),
        textSubtle = Color(0xFF8391A5),
        textLink = Color(0xFF93C5FD),
        textInverse = Color(0xFF0F172A),
        borderSubtle = Color(0xFF1F2430),
        borderDefault = Color(0xFF2A3040),
        borderStrong = Color(0xFF64748B),
        actionPrimary = Color(0xFF60A5FA),
        actionPrimaryHover = Color(0xFF93C5FD),
        actionOnPrimary = Color(0xFF0B0D12),
        actionSecondary = Color(0xFF1F2430),
        actionOnSecondary = Color(0xFFF1F5F9),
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
        focusRing = Color(0xFF60A5FA),
        overlayScrim = Color(0xB3000000),
        data1 = Color(0xFF60A5FA),
        data2 = Color(0xFF2DD4BF),
        data3 = Color(0xFFFBBF24),
        data4 = Color(0xFFF472B6),
        data5 = Color(0xFFA78BFA),
        data6 = Color(0xFFA3E635),
        financeGain = Color(0xFF4ADE80),
        financeLoss = Color(0xFFF87171),
        financeReference = Color(0xFFFBBF24),
        financeCeiling = Color(0xFFA78BFA),
        financeFloor = Color(0xFF2DD4BF),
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
    val md = 8.dp
    val lg = 12.dp
    val xl = 16.dp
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
