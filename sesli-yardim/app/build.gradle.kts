plugins { id("com.android.application"); id("org.jetbrains.kotlin.android") }
android {
    namespace = "com.sesliyardim.app"
    compileSdk = 35
    defaultConfig {
        applicationId = "com.sesliyardim.app"
        minSdk = 29
        targetSdk = 35
        versionCode = 1
        versionName = "0.1.0"
        ndk { abiFilters += listOf("arm64-v8a") }
    }
    compileOptions { sourceCompatibility = JavaVersion.VERSION_17; targetCompatibility = JavaVersion.VERSION_17 }
    kotlinOptions { jvmTarget = "17" }
    packaging { jniLibs { pickFirsts += "**/libc++_shared.so" } }
    androidResources { noCompress += listOf("onnx", "mdl", "fst", "conf") }
}
dependencies {
    implementation("com.alphacephei:vosk-android:0.3.47")
    implementation(files("libs/sherpa-onnx-1.11.2.aar"))
    testImplementation("junit:junit:4.13.2")
}
val verifyOfflineAssets by tasks.registering {
    doLast {
        listOf("src/main/assets/asr/final.mdl", "src/main/assets/spk/final.ext.raw", "src/main/assets/tts/tr_TR-dfki-medium.onnx", "src/main/assets/tts/tokens.txt", "src/main/assets/tts/espeak-ng-data", "libs/sherpa-onnx-1.11.2.aar").forEach {
            check(file(it).exists()) { "Missing offline asset: $it. Run scripts/prepare-models.sh before building." }
        }
    }
}
tasks.named("preBuild") { dependsOn(verifyOfflineAssets) }
