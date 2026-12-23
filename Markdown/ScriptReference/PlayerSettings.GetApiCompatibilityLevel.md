---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetApiCompatibilityLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetApiCompatibilityLevel.html"
source_sha256: a34206f4dd2bbebbe25b9feea096b2cf3320357dc150f7322a6dedb47fe8c1e5
---

# [PlayerSettings](PlayerSettings.md).GetApiCompatibilityLevel

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static ApiCompatibilityLevel GetApiCompatibilityLevel(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**ApiCompatibilityLevel**
Returns the ApiCompatibilityLevel associated with a [NamedBuildTarget](Build.NamedBuildTarget.md).

### Description

Gets .NET API compatibility level for specified build target.

---

## Declaration

```csharp
Obsolete 


public static ApiCompatibilityLevel GetApiCompatibilityLevel(BuildTargetGroup buildTargetGroup);
```

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
