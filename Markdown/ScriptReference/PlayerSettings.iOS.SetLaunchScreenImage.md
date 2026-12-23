---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.iOS.SetLaunchScreenImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.iOS.SetLaunchScreenImage.html"
source_sha256: 64e3c69dc00efcf1969f8443ae7ec3c8c1b0b05570503eee2da48cde44e58f58
---

# [PlayerSettings.iOS](PlayerSettings.iOS.md).SetLaunchScreenImage

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetLaunchScreenImage(Texture2D image,
iOSLaunchScreenImageType type);
```

### Description

Sets the image to display on screen when the game launches for the specified iOS device.

This function adds the specified image to the launch screen's Interface Builder (.xib) file in the generated iOS Xcode project. The image is only used by [iOSLaunchScreenType.ImageAndBackgroundConstant](iOSLaunchScreenType.ImageAndBackgroundConstant.md) and [iOSLaunchScreenType.ImageAndBackgroundRelative](iOSLaunchScreenType.ImageAndBackgroundRelative.md). Use the [PlayerSettings.iOS.SetiPhoneLaunchScreenType](PlayerSettings.iOS.SetiPhoneLaunchScreenType.md) or [PlayerSettings.iOS.SetiPadLaunchScreenType](PlayerSettings.iOS.SetiPadLaunchScreenType.md) functions to set the launch screen type for your target device.
