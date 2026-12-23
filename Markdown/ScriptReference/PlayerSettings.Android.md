---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android.html"
source_sha256: b3d0c408f0b962a24193db9ae18e0a0ad4bfa875c974a354387424bf0394a2bc
---

# Android

class in
UnityEditor

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Android specific Player settings.

Use these settings to configure how Unity builds and displays your final application for the Android platform.

```csharp
using UnityEngine;
using UnityEditor;

public class AndroidPlayerSettingsSamples : MonoBehaviour
{
    [MenuItem("Tools/Set Android Player settings")]
    public static void SetAndroidPlayerSettings()
    {
        // Set autoRotation behaviour value to user or sensor
        PlayerSettings.Android.autoRotationBehavior = AndroidAutoRotationBehavior.User;
        // Log the current value of autoRotationBehavior
        Debug.Log($"autoRotationBehavior: {PlayerSettings.Android.autoRotationBehavior}");
        
        // Set min aspect ratio to 2.0f
        PlayerSettings.Android.minAspectRatio = 2.0f;
        // Log the minimum aspect ratio
        Debug.Log($"minAspectRatio: {PlayerSettings.Android.minAspectRatio}");
        
        // Set minimum SDK version
        PlayerSettings.Android.minSdkVersion = AndroidSdkVersions.AndroidApiLevel30;
        // Log the minimum SDK version
        Debug.Log($"minSdkVersion: {PlayerSettings.Android.minSdkVersion}");
        
        // Set targetSdkversion
        PlayerSettings.Android.targetSdkVersion = AndroidSdkVersions.AndroidApiLevel30;
        // Log the targetSdkVersion setting
        Debug.Log($"targetSdkVersion: {PlayerSettings.Android.targetSdkVersion}");
        
        // Set textureCompressionFormats to ETC2 and ASTC texture formats
        PlayerSettings.Android.textureCompressionFormats = new TextureCompressionFormat[]
        {
            TextureCompressionFormat.ETC2,
            TextureCompressionFormat.ASTC
        };
        // Log each configured texture compression format
        foreach (TextureCompressionFormat format in PlayerSettings.Android.textureCompressionFormats)
        {
            Debug.Log($"Configured Texture Compression Format: {format}");
        }
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [androidTVCompatibility](PlayerSettings.Android-androidTVCompatibility.md) | Provide a build that is Android TV compatible. |
| [androidVulkanDeviceFilterListAsset](PlayerSettings.Android-androidVulkanDeviceFilterListAsset.md) | Specifies an VulkanDeviceFilterLists asset which provides filtering criteria for allowing or denying Android devices from using Vulkan API and selecting Graphics Jobs mode when running Unity applications. |
| [appCategory](PlayerSettings.Android-appCategory.md) | Specify the category for your application that best represents its primary functionality. |
| [applicationEntry](PlayerSettings.Android-applicationEntry.md) | Application entry classes to include.Note: You can specify multiple application entries for development purposes, this will cause two application icons to appear on Android device. You should always specify a single entry when publishing your app to a store. |
| [ARCoreEnabled](PlayerSettings.Android.ARCoreEnabled.md) | Enable support for Google ARCore on supported devices. |
| [autoRotationBehavior](PlayerSettings.Android-autoRotationBehavior.md) | Indicate whether your application window rotates based on device orientation settings (User) or device orientation sensor (Sensor), when default orientation is Auto Rotation. |
| [blitType](PlayerSettings.Android-blitType.md) | Choose how content is drawn to the screen. |
| [buildApkPerCpuArchitecture](PlayerSettings.Android-buildApkPerCpuArchitecture.md) | Create a separate APK for each CPU architecture. |
| [bundleVersionCode](PlayerSettings.Android-bundleVersionCode.md) | Android bundle version code. |
| [defaultWindowHeight](PlayerSettings.Android-defaultWindowHeight.md) | The default vertical size of the Android Player window in pixels. |
| [defaultWindowWidth](PlayerSettings.Android-defaultWindowWidth.md) | The default horizontal size of the Android Player window in pixels. |
| [disableDepthAndStencilBuffers](PlayerSettings.Android-disableDepthAndStencilBuffers.md) | Disable Depth and Stencil Buffers. |
| [displayOptions](PlayerSettings.Android-displayOptions.md) | Defines Android display settings that determine how your application renders on the Android devices at runtime. |
| [enableArmv9SecurityFeatures](PlayerSettings.Android-enableArmv9SecurityFeatures.md) | Enable Armv9 security features, including Pointer Authentication (PAuth, PAC) and Branch Target Identification (BTI) for Arm64 builds. |
| [forceInternetPermission](PlayerSettings.Android-forceInternetPermission.md) | Force internet permission flag. |
| [forceSDCardPermission](PlayerSettings.Android-forceSDCardPermission.md) | Force SD card permission. |
| [fullscreenMode](PlayerSettings.Android-fullscreenMode.md) | The display mode for Android Player builds of your application. |
| [keyaliasName](PlayerSettings.Android-keyaliasName.md) | Android key alias name. |
| [keyaliasPass](PlayerSettings.Android-keyaliasPass.md) | Password for the key used for signing an Android application. |
| [keystoreName](PlayerSettings.Android-keystoreName.md) | Contains the path to the Android keystore file. |
| [keystorePass](PlayerSettings.Android-keystorePass.md) | Android keystore password. |
| [maxAspectRatio](PlayerSettings.Android-maxAspectRatio.md) | Maximum aspect ratio supported by the application. |
| [minAspectRatio](PlayerSettings.Android-minAspectRatio.md) | Minimum aspect ratio which is supported by the application. |
| [minifyDebug](PlayerSettings.Android-minifyDebug.md) | Enable to minify debug build. |
| [minifyRelease](PlayerSettings.Android-minifyRelease.md) | Enable to minify release build. |
| [minimumWindowHeight](PlayerSettings.Android-minimumWindowHeight.md) | The minimum vertical size of the Android Player window in pixels. |
| [minimumWindowWidth](PlayerSettings.Android-minimumWindowWidth.md) | The minimum horizontal size of the Android Player window in pixels. |
| [minSdkVersion](PlayerSettings.Android-minSdkVersion.md) | The minimum API level required for your application to run. |
| [minSupportedSdkVersion](PlayerSettings.Android-minSupportedSdkVersion.md) | Minimum supported Android API level. |
| [optimizedFramePacing](PlayerSettings.Android-optimizedFramePacing.md) | Enable optimized frame pacing. |
| [predictiveBackSupport](PlayerSettings.Android-predictiveBackSupport.md) | Enable to use Android's OnBackInvokedCallback for handling back events on Android 13 and above. |
| [preferredDataLocation](PlayerSettings.Android-preferredDataLocation.md) | Preferred data location. |
| [preferredInstallLocation](PlayerSettings.Android-preferredInstallLocation.md) | Preferred application install location. |
| [renderOutsideSafeArea](PlayerSettings.Android-renderOutsideSafeArea.md) | Extends rendering layout into display cutout area, utilizing all of the available screen space. |
| [reportGooglePlayAppDependencies](PlayerSettings.Android-reportGooglePlayAppDependencies.md) | Indicates whether to track application dependencies for Google Play Store verification. |
| [resizeableActivity](PlayerSettings.Android-resizeableActivity.md) | Indicates whether your Android application is resizable. |
| [runWithoutFocus](PlayerSettings.Android-runWithoutFocus.md) | Allows your application to continue to run even when it’s not in focus. |
| [showActivityIndicatorOnLoading](PlayerSettings.Android-showActivityIndicatorOnLoading.md) | Application should show ActivityIndicator when loading. |
| [splashScreenScale](PlayerSettings.Android-splashScreenScale.md) | Android splash screen scale mode. |
| [splitApplicationBinary](PlayerSettings.Android-splitApplicationBinary.md) | Split application binary into modules. |
| [startInFullscreen](PlayerSettings.Android-startInFullscreen.md) | Start in fullscreen mode. |
| [targetArchitectures](PlayerSettings.Android-targetArchitectures.md) | A set of CPU architectures for the Android build target. |
| [targetSdkVersion](PlayerSettings.Android-targetSdkVersion.md) | The target API level of your application. |
| [textureCompressionFormats](PlayerSettings.Android-textureCompressionFormats.md) | Target texture compression formats. |
| [useCustomKeystore](PlayerSettings.Android-useCustomKeystore.md) | Enable application signing with a custom keystore. |
