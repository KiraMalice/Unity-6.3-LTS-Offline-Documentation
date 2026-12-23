---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetSupportedIconKinds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetSupportedIconKinds.html"
source_sha256: d430ebc958cea9d8e48364f018ad20f2aae2928eda47a8a1fb8328297d5fd499
---

# [PlayerSettings](PlayerSettings.md).GetSupportedIconKinds

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static PlatformIconKind[] GetSupportedIconKinds(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Description

Retrieves all [PlatformIconKind](PlatformIconKind.md) values supported by the specified build target.

Additional resources: [PlayerSettings.GetPlatformIcons](PlayerSettings.GetPlatformIcons.md), [PlayerSettings.SetPlatformIcons](PlayerSettings.SetPlatformIcons.md), PlayerSettings.GetSupportedIconKindsForPlatform (deprecated overload).
