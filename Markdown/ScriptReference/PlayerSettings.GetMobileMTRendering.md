---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetMobileMTRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetMobileMTRendering.html"
source_sha256: 9cedc4c47c715a021112a0ace79253aa8231d92891923bad8fbd69015edc3110
---

# [PlayerSettings](PlayerSettings.md).GetMobileMTRendering

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool GetMobileMTRendering(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). (Only iOS, tvOS and Android). |

### Returns

**bool**
Returns true if multithreaded rendering option for build target is enabled.

### Description

Check if multithreaded rendering option for mobile platform is enabled.

---

## Declaration

```csharp
Obsolete 


public static bool GetMobileMTRendering(BuildTargetGroup targetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | Mobile platform (Only iOS, tvOS and Android). |

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
