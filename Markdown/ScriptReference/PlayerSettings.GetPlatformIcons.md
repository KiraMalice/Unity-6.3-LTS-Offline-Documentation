---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetPlatformIcons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetPlatformIcons.html"
source_sha256: fed5d7bc7bd041ec98a9cac16f0d4b3165f6e444bbb2b3a343e0250ee7365f6b
---

# [PlayerSettings](PlayerSettings.md).GetPlatformIcons

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static PlatformIcon[] GetPlatformIcons(Build.NamedBuildTarget buildTarget,
PlatformIconKind kind);
```

## Declaration

```csharp
Obsolete 


public static PlatformIcon[] GetPlatformIcons(BuildTargetGroup platform,
PlatformIconKind kind);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| kind | The [PlatformIconKind](PlatformIconKind.md). |

### Description

Gets the list of available icon slots for the specified build target and [kind](PlatformIconKind.md). The [BuildTargetGroup](BuildTargetGroup.md) overload is marked for deprecation in the future; use the NamedBuildTarget overload.

Returns the [PlatformIcon](PlatformIcon.md) slot array for the given build target and kind. Slot count is fixed per platform and kind. Assign textures to each slot using [PlatformIcon.SetTexture](PlatformIcon.SetTexture.md) or [PlatformIcon.SetTextures](PlatformIcon.SetTextures.md). Pass the same array to [PlayerSettings.SetPlatformIcons](PlayerSettings.SetPlatformIcons.md).  
  
Additional resources: [PlayerSettings.SetPlatformIcons](PlayerSettings.SetPlatformIcons.md), [PlayerSettings.GetSupportedIconKinds](PlayerSettings.GetSupportedIconKinds.md), [PlayerSettings.SetIcons](PlayerSettings.SetIcons.md).
