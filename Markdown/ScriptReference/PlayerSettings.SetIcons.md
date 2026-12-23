---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetIcons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetIcons.html"
source_sha256: 9643beb845717eaac208f0bf78c0541ef7bf3437d5e2a6c57d7f9d87f0482f06
---

# [PlayerSettings](PlayerSettings.md).SetIcons

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetIcons(Build.NamedBuildTarget buildTarget,
Texture2D[] icons,
IconKind kind);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Description

Assigns a list of icons for the specified platform.

Most platforms support viewing icons in multiple sizes so Unity lets you specify multiple icon textures for each platform.
Unity only assigns the list of icons if the following is true:

- The list is the same length as the list of icon sizes returned by [PlayerSettings.GetIconSizes](PlayerSettings.GetIconSizes.md).
- The Editor supports the specified platform.

Only iOS supports icons which have an [IconKind](IconKind.md) other than [IconKind.Application](IconKind.Application.md). Unity copies Icons assigned to [IconKind.Application](IconKind.Application.md), [IconKind.Settings](IconKind.Settings.md), [IconKind.Notification](IconKind.Notification.md), and [IconKind.Spotlight](IconKind.Spotlight.md) to the appropriate slots in the generated Xcode project.   
  
On Android, `SetIcons` affects only `Legacy` launcher icons as [IconKind](IconKind.md) values map to `Legacy`. For Adaptive or Round icons, use [PlayerSettings.GetPlatformIcons](PlayerSettings.GetPlatformIcons.md) and [PlayerSettings.SetPlatformIcons](PlayerSettings.SetPlatformIcons.md). Calling the method with an empty Texture2D array removes all icons currently set for [IconKind](IconKind.md).  
  
Additional resources: [PlayerSettings.GetPlatformIcons](PlayerSettings.GetPlatformIcons.md), [PlayerSettings.SetPlatformIcons](PlayerSettings.SetPlatformIcons.md), [PlayerSettings.GetIconSizes](PlayerSettings.GetIconSizes.md), PlayerSettings.SetIconsForTargetGroup (deprecated overload).
