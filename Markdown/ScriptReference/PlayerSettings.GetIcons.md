---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetIcons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetIcons.html"
source_sha256: 7a387a977071aea3e8d5939d5ff1671566a2356a743c225960ed3e024407a8a2
---

# [PlayerSettings](PlayerSettings.md).GetIcons

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static Texture2D[] GetIcons(Build.NamedBuildTarget buildTarget,
IconKind kind);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| kind | The [IconKind](IconKind.md). |

### Description

Returns the list of assigned icons for the specified build target.

Unity enables you to specify multiple icon textures for each platform.  
  
Each texture in the returned array corresponds to an entry in the list of icon sizes returned by [PlayerSettings.GetIconSizes](PlayerSettings.GetIconSizes.md). By default, `GetIcons` returns all icons for a platform unless you specify an [IconKind](IconKind.md) value. Only iOS supports icons which have a different kind than [IconKind.Application](IconKind.Application.md). On Android, this method returns only Legacy launcher icons. Use [PlayerSettings.GetPlatformIcons](PlayerSettings.GetPlatformIcons.md) for Adaptive or Round icons.  
  
Additional resources: [PlayerSettings.GetIconSizes](PlayerSettings.GetIconSizes.md), [PlayerSettings.GetPlatformIcons](PlayerSettings.GetPlatformIcons.md), [PlayerSettings.SetIcons](PlayerSettings.SetIcons.md), PlayerSettings.GetIconsForTargetGroup (deprecated overload).
