// SINH TỰ ĐỘNG bởi `uid tokens export --to swiftui` — đừng sửa tay.
import SwiftUI
#if canImport(UIKit)
import UIKit
#endif

private extension Color {
    static func uid(light: (Double, Double, Double, Double), dark: (Double, Double, Double, Double)) -> Color {
        #if canImport(UIKit)
        return Color(UIColor { trait in
            let c = trait.userInterfaceStyle == .dark ? dark : light
            return UIColor(red: c.0, green: c.1, blue: c.2, alpha: c.3)
        })
        #else
        return Color(red: light.0, green: light.1, blue: light.2, opacity: light.3)
        #endif
    }
}

public enum UIDColor {
    public static let bgDefault = Color.uid(light: (0.973, 0.980, 0.988, 1.000), dark: (0.043, 0.051, 0.071, 1.000))
    public static let bgSubtle = Color.uid(light: (0.945, 0.961, 0.976, 1.000), dark: (0.059, 0.090, 0.165, 1.000))
    public static let bgInverse = Color.uid(light: (0.059, 0.090, 0.165, 1.000), dark: (0.973, 0.980, 0.988, 1.000))
    public static let surfaceDefault = Color.uid(light: (1.000, 1.000, 1.000, 1.000), dark: (0.071, 0.082, 0.110, 1.000))
    public static let surfaceRaised = Color.uid(light: (1.000, 1.000, 1.000, 1.000), dark: (0.102, 0.118, 0.153, 1.000))
    public static let surfaceSunken = Color.uid(light: (0.945, 0.961, 0.976, 1.000), dark: (0.027, 0.031, 0.043, 1.000))
    public static let surfaceOverlay = Color.uid(light: (1.000, 1.000, 1.000, 1.000), dark: (0.102, 0.118, 0.153, 1.000))
    public static let textDefault = Color.uid(light: (0.059, 0.090, 0.165, 1.000), dark: (0.945, 0.961, 0.976, 1.000))
    public static let textMuted = Color.uid(light: (0.278, 0.333, 0.412, 1.000), dark: (0.580, 0.639, 0.722, 1.000))
    public static let textSubtle = Color.uid(light: (0.345, 0.396, 0.467, 1.000), dark: (0.514, 0.569, 0.647, 1.000))
    public static let textLink = Color.uid(light: (0.118, 0.251, 0.686, 1.000), dark: (0.576, 0.773, 0.992, 1.000))
    public static let textInverse = Color.uid(light: (0.973, 0.980, 0.988, 1.000), dark: (0.059, 0.090, 0.165, 1.000))
    public static let borderSubtle = Color.uid(light: (0.886, 0.910, 0.941, 1.000), dark: (0.122, 0.141, 0.188, 1.000))
    public static let borderDefault = Color.uid(light: (0.796, 0.835, 0.882, 1.000), dark: (0.165, 0.188, 0.251, 1.000))
    public static let borderStrong = Color.uid(light: (0.392, 0.455, 0.545, 1.000), dark: (0.392, 0.455, 0.545, 1.000))
    public static let actionPrimary = Color.uid(light: (0.118, 0.251, 0.686, 1.000), dark: (0.376, 0.647, 0.980, 1.000))
    public static let actionPrimaryHover = Color.uid(light: (0.118, 0.227, 0.541, 1.000), dark: (0.576, 0.773, 0.992, 1.000))
    public static let actionOnPrimary = Color.uid(light: (1.000, 1.000, 1.000, 1.000), dark: (0.043, 0.051, 0.071, 1.000))
    public static let actionSecondary = Color.uid(light: (0.945, 0.961, 0.976, 1.000), dark: (0.122, 0.141, 0.188, 1.000))
    public static let actionOnSecondary = Color.uid(light: (0.059, 0.090, 0.165, 1.000), dark: (0.945, 0.961, 0.976, 1.000))
    public static let actionDanger = Color.uid(light: (0.863, 0.149, 0.149, 1.000), dark: (0.973, 0.443, 0.443, 1.000))
    public static let actionOnDanger = Color.uid(light: (1.000, 1.000, 1.000, 1.000), dark: (0.043, 0.051, 0.071, 1.000))
    public static let statusSuccess = Color.uid(light: (0.086, 0.639, 0.290, 1.000), dark: (0.290, 0.871, 0.502, 1.000))
    public static let statusSuccessBg = Color.uid(light: (0.941, 0.992, 0.957, 1.000), dark: (0.020, 0.180, 0.086, 1.000))
    public static let statusSuccessText = Color.uid(light: (0.086, 0.396, 0.204, 1.000), dark: (0.525, 0.937, 0.675, 1.000))
    public static let statusWarning = Color.uid(light: (0.851, 0.467, 0.024, 1.000), dark: (0.984, 0.749, 0.141, 1.000))
    public static let statusWarningBg = Color.uid(light: (1.000, 0.984, 0.922, 1.000), dark: (0.271, 0.102, 0.012, 1.000))
    public static let statusWarningText = Color.uid(light: (0.573, 0.251, 0.055, 1.000), dark: (0.992, 0.902, 0.541, 1.000))
    public static let statusDanger = Color.uid(light: (0.863, 0.149, 0.149, 1.000), dark: (0.973, 0.443, 0.443, 1.000))
    public static let statusDangerBg = Color.uid(light: (0.996, 0.949, 0.949, 1.000), dark: (0.271, 0.039, 0.039, 1.000))
    public static let statusDangerText = Color.uid(light: (0.600, 0.106, 0.106, 1.000), dark: (0.988, 0.647, 0.647, 1.000))
    public static let statusInfo = Color.uid(light: (0.145, 0.388, 0.922, 1.000), dark: (0.376, 0.647, 0.980, 1.000))
    public static let statusInfoBg = Color.uid(light: (0.937, 0.965, 1.000, 1.000), dark: (0.090, 0.145, 0.329, 1.000))
    public static let statusInfoText = Color.uid(light: (0.118, 0.251, 0.686, 1.000), dark: (0.576, 0.773, 0.992, 1.000))
    public static let focusRing = Color.uid(light: (0.114, 0.306, 0.847, 1.000), dark: (0.376, 0.647, 0.980, 1.000))
    public static let overlayScrim = Color.uid(light: (0.059, 0.090, 0.165, 0.600), dark: (0.000, 0.000, 0.000, 0.702))
    public static let data1 = Color.uid(light: (0.145, 0.388, 0.922, 1.000), dark: (0.376, 0.647, 0.980, 1.000))
    public static let data2 = Color.uid(light: (0.051, 0.580, 0.533, 1.000), dark: (0.176, 0.831, 0.749, 1.000))
    public static let data3 = Color.uid(light: (0.851, 0.467, 0.024, 1.000), dark: (0.984, 0.749, 0.141, 1.000))
    public static let data4 = Color.uid(light: (0.859, 0.153, 0.467, 1.000), dark: (0.957, 0.447, 0.714, 1.000))
    public static let data5 = Color.uid(light: (0.486, 0.227, 0.929, 1.000), dark: (0.655, 0.545, 0.980, 1.000))
    public static let data6 = Color.uid(light: (0.302, 0.486, 0.059, 1.000), dark: (0.639, 0.902, 0.208, 1.000))
    public static let financeGain = Color.uid(light: (0.082, 0.502, 0.239, 1.000), dark: (0.290, 0.871, 0.502, 1.000))
    public static let financeLoss = Color.uid(light: (0.725, 0.110, 0.110, 1.000), dark: (0.973, 0.443, 0.443, 1.000))
    public static let financeReference = Color.uid(light: (0.706, 0.325, 0.035, 1.000), dark: (0.984, 0.749, 0.141, 1.000))
    public static let financeCeiling = Color.uid(light: (0.427, 0.157, 0.851, 1.000), dark: (0.655, 0.545, 0.980, 1.000))
    public static let financeFloor = Color.uid(light: (0.059, 0.463, 0.431, 1.000), dark: (0.176, 0.831, 0.749, 1.000))
}

public enum UIDSpace {
    public static let sPx: CGFloat = 1
    public static let s0: CGFloat = 0
    public static let s1: CGFloat = 4
    public static let s2: CGFloat = 8
    public static let s3: CGFloat = 12
    public static let s4: CGFloat = 16
    public static let s5: CGFloat = 20
    public static let s6: CGFloat = 24
    public static let s8: CGFloat = 32
    public static let s10: CGFloat = 40
    public static let s12: CGFloat = 48
    public static let s16: CGFloat = 64
    public static let s20: CGFloat = 80
    public static let s24: CGFloat = 96
    public static let s32: CGFloat = 128
}

public enum UIDRadius {
    public static let none: CGFloat = 0
    public static let xs: CGFloat = 2
    public static let sm: CGFloat = 4
    public static let md: CGFloat = 8
    public static let lg: CGFloat = 12
    public static let xl: CGFloat = 16
    public static let xl2: CGFloat = 24
    public static let pill: CGFloat = 9999
}

public enum UIDMotion {
    public static let instant: Double = 0.05
    public static let fast: Double = 0.12
    public static let base: Double = 0.2
    public static let moderate: Double = 0.3
    public static let slow: Double = 0.45
    public static let slower: Double = 0.7
    public static let reveal: Double = 0.8
    public static func standard(_ duration: Double) -> Animation { .timingCurve(0.2, 0, 0, 1, duration: duration) }
    public static func decelerate(_ duration: Double) -> Animation { .timingCurve(0, 0, 0.2, 1, duration: duration) }
    public static func accelerate(_ duration: Double) -> Animation { .timingCurve(0.4, 0, 1, 1, duration: duration) }
    public static func emphasizedDecelerate(_ duration: Double) -> Animation { .timingCurve(0.05, 0.7, 0.1, 1, duration: duration) }
    public static func emphasizedAccelerate(_ duration: Double) -> Animation { .timingCurve(0.3, 0, 0.8, 0.15, duration: duration) }
    public static func expoOut(_ duration: Double) -> Animation { .timingCurve(0.16, 1, 0.3, 1, duration: duration) }
    public static func backOut(_ duration: Double) -> Animation { .timingCurve(0.34, 1.56, 0.64, 1, duration: duration) }
    public static func linear(_ duration: Double) -> Animation { .timingCurve(0, 0, 1, 1, duration: duration) }
}
