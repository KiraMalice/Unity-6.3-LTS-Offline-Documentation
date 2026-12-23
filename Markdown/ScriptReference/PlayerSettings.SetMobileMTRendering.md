---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetMobileMTRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetMobileMTRendering.html"
source_sha256: ce5a3eb01ddb860a429cbf179e2d0152b34bb92f666abe45ac6ae8e1e5a43251
---

# [PlayerSettings](PlayerSettings.md).SetMobileMTRendering

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetMobileMTRendering(Build.NamedBuildTarget buildTarget,
bool enable);
```

## Declaration

```csharp
Obsolete 


public static void SetMobileMTRendering(BuildTargetGroup targetGroup,
bool enable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | Mobile platform (Only iOS, tvOS and Android). |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md) (Only iOS, tvOS and Android). |

### Description

Enable or disable multithreaded rendering option for mobile platform.

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
