// Kiểm biên dịch BookingScreen.kt bằng Compose Multiplatform (desktop JVM).
// Cùng API androidx.compose.* nhưng KHÔNG phải build Android thật (môi trường tạo repo không tới được Google Maven).
// Chạy: cd compile-check && gradle compileKotlin
plugins {
    kotlin("jvm") version "2.0.21"
    id("org.jetbrains.kotlin.plugin.compose") version "2.0.21"
    id("org.jetbrains.compose") version "1.7.0"
}
dependencies {
    implementation(compose.desktop.currentOs)
    implementation(compose.material3)
    implementation(compose.materialIconsExtended)
}
kotlin {
    jvmToolchain(21)
    sourceSets["main"].kotlin.srcDirs("..", "../tokens")
}
