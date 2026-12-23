---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetIconSizes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetIconSizes.html"
source_sha256: 40d4d73a4d7b461e389885b2be50fca5ab90434ed1193c8b6dfcfb5f9362aa82
---

# [PlayerSettings](PlayerSettings.md).GetIconSizes

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int[] GetIconSizes(Build.NamedBuildTarget buildTarget,
IconKind kind);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Description

Returns a list of icon sizes for the specified platform.

Unity enables you to specify multiple icon textures for each platform.  
  
Use this function to get the icon sizes for a specified platform. Each returned size includes the icon's width and height in pixels. By default, [PlayerSettings.GetIcons](PlayerSettings.GetIcons.md) returns all icons for a platform unless you specify an [IconKind](IconKind.md) value. Only iOS supports icons which have a different kind than [IconKind.Application](IconKind.Application.md).  
  
Additional resources: PlayerSettings.GetIconSizesForTargetGroup (deprecated overload).
