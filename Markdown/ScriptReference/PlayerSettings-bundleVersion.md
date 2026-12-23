---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-bundleVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-bundleVersion.html"
source_sha256: 778a4d1e16abaa23b9fe46686e781c70dfaec65701e6a06ca6d06d18e71fed17
---

# [PlayerSettings](PlayerSettings.md).bundleVersion

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string bundleVersion;
```

### Description

The application’s global version number string.

This is the master version string for your project, corresponding to the `Version` field in the Player Settings UI. It is shared across all platforms and is the value returned by [Application.version](Application-version.md) at runtime.  
  
How this string is used depends on the target platform:

- **Android:** Maps to `versionName`. This is the user-facing version displayed in the Google Play Store.
- **iOS / macOS:** Maps to `CFBundleShortVersionString`. This is the `Version` field in the Xcode project and the marketing version in the App Store.
- **Windows / Linux:** Populates the executable's file metadata (specifically the `File Version` and `Product Version` fields on Windows).
- **WebGL:** Included in the build's metadata.

**Note**: While this is the user-facing version, many platforms require an internal build number for store submissions. Refer to [PlayerSettings.Android.bundleVersionCode](PlayerSettings.Android-bundleVersionCode.md), [PlayerSettings.iOS.buildNumber](PlayerSettings.iOS-buildNumber.md), [PlayerSettings.tvOS.buildNumber](PlayerSettings.tvOS-buildNumber.md), [PlayerSettings.VisionOS.buildNumber](PlayerSettings.VisionOS-buildNumber.md).
