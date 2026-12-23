---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.iOS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.iOS.html"
source_sha256: 901e5d2b44ad57c04cf3054415a32f190d1d5c1a791ec6e75c393e76d4c632b2
---

# iOS

class in
UnityEditor

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

iOS specific player settings.

### Static Properties

| Property | Description |
| --- | --- |
| [appInBackgroundBehavior](PlayerSettings.iOS-appInBackgroundBehavior.md) | Application behavior when entering background. |
| [appleDeveloperTeamID](PlayerSettings.iOS-appleDeveloperTeamID.md) | Set this property with your Apple Developer Team ID. You can find this on the Apple Developer website under Account > Membership . This sets the Team ID for the generated Xcode project, allowing developers to use the Build and Run functionality. An Apple Developer Team ID must be set here for automatic signing of your app. |
| [appleEnableAutomaticSigning](PlayerSettings.iOS-appleEnableAutomaticSigning.md) | Set this property to true for Xcode to attempt to automatically sign your app based on your appleDeveloperTeamID. |
| [applicationDisplayName](PlayerSettings.iOS-applicationDisplayName.md) | iOS application display name. |
| [backgroundModes](PlayerSettings.iOS-backgroundModes.md) | Supported background execution modes (when appInBackgroundBehavior is set to iOSAppInBackgroundBehavior.Custom). |
| [buildNumber](PlayerSettings.iOS-buildNumber.md) | The build number of the bundle |
| [cameraUsageDescription](PlayerSettings.iOS-cameraUsageDescription.md) | Describes the reason for access to the user's camera. |
| [deferSystemGesturesMode](PlayerSettings.iOS-deferSystemGesturesMode.md) | Defer system gestures until the second swipe on specific edges. |
| [disableDepthAndStencilBuffers](PlayerSettings.iOS-disableDepthAndStencilBuffers.md) | Disable Depth and Stencil Buffers. |
| [forceHardShadowsOnMetal](PlayerSettings.iOS-forceHardShadowsOnMetal.md) | Should hard shadows be enforced when running on (mobile) Metal. |
| [hideHomeButton](PlayerSettings.iOS-hideHomeButton.md) | Specifies whether the home button should be hidden in the iOS build of this application. |
| [iOSManualProvisioningProfileID](PlayerSettings.iOS-iOSManualProvisioningProfileID.md) | A provisioning profile Universally Unique Identifier (UUID) that Xcode will use to build your iOS app in Manual Signing mode. |
| [iOSManualProvisioningProfileType](PlayerSettings.iOS-iOSManualProvisioningProfileType.md) | A ProvisioningProfileType that will be set when building an iOS Xcode project. |
| [iOSUrlSchemes](PlayerSettings.iOS-iOSUrlSchemes.md) | An array of URL Schemes that are supported by the app. |
| [locationUsageDescription](PlayerSettings.iOS-locationUsageDescription.md) | Describes the reason for access to the user's location data. |
| [microphoneUsageDescription](PlayerSettings.iOS-microphoneUsageDescription.md) | Describes the reason for access to the user's microphone. |
| [prerenderedIcon](PlayerSettings.iOS-prerenderedIcon.md) | Icon is prerendered. |
| [requiresFullScreen](PlayerSettings.iOS-requiresFullScreen.md) | RequiresFullScreen maps to Apple's plist build setting UIRequiresFullScreen, which is used to opt out of being eligible to participate in Slide Over and Split View for iOS 9.0 multitasking. |
| [requiresPersistentWiFi](PlayerSettings.iOS-requiresPersistentWiFi.md) | Application requires persistent WiFi. |
| [scriptCallOptimization](PlayerSettings.iOS-scriptCallOptimization.md) | Script calling optimization. |
| [sdkVersion](PlayerSettings.iOS-sdkVersion.md) | Set the iOS SDK version to use in the application. |
| [showActivityIndicatorOnLoading](PlayerSettings.iOS-showActivityIndicatorOnLoading.md) | Application should show ActivityIndicator when loading. |
| [simulatorSdkArchitecture](PlayerSettings.iOS-simulatorSdkArchitecture.md) | Choose architecture to build for iOS Simulator. |
| [statusBarStyle](PlayerSettings.iOS-statusBarStyle.md) | Status bar style. |
| [targetDevice](PlayerSettings.iOS-targetDevice.md) | Targeted device. |
| [targetOSVersionString](PlayerSettings.iOS-targetOSVersionString.md) | Deployment minimal version of iOS. |
| [tvOSManualProvisioningProfileID](PlayerSettings.iOS-tvOSManualProvisioningProfileID.md) | A provisioning profile Universally Unique Identifier (UUID) that Xcode will use to build your tvOS app in Manual Signing mode. |
| [tvOSManualProvisioningProfileType](PlayerSettings.iOS-tvOSManualProvisioningProfileType.md) | A ProvisioningProfileType that will be set when building a tvOS Xcode project. |
| [useOnDemandResources](PlayerSettings.iOS-useOnDemandResources.md) | Indicates whether application will use On Demand Resources (ODR) API. |
| [VisionOSManualProvisioningProfileID](PlayerSettings.iOS.VisionOSManualProvisioningProfileID.md) | A provisioning profile Universally Unique Identifier (UUID) that Xcode will use to build your visionOS app in Manual Signing mode. |
| [VisionOSManualProvisioningProfileType](PlayerSettings.iOS.VisionOSManualProvisioningProfileType.md) | A ProvisioningProfileType that will be set when building a visionOS Xcode project. |

### Static Methods

| Method | Description |
| --- | --- |
| [SetiPadLaunchScreenType](PlayerSettings.iOS.SetiPadLaunchScreenType.md) | Sets the mode which will be used to generate the app's launch screen Interface Builder (.xib) file for iPad. |
| [SetiPhoneLaunchScreenType](PlayerSettings.iOS.SetiPhoneLaunchScreenType.md) | Sets the mode which will be used to generate the app's launch screen Interface Builder (.xib) file for iPhone. |
| [SetLaunchScreenImage](PlayerSettings.iOS.SetLaunchScreenImage.md) | Sets the image to display on screen when the game launches for the specified iOS device. |
