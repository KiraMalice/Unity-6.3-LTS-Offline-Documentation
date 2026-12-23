---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetApiCompatibilityLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetApiCompatibilityLevel.html"
source_sha256: af3955d05808e9b2ebbc76dba19e2c0a00f8cf25d62d7a7401671439f0820ad3
---

# [PlayerSettings](PlayerSettings.md).SetApiCompatibilityLevel

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetApiCompatibilityLevel(Build.NamedBuildTarget buildTarget,
ApiCompatibilityLevel value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Description

Sets .NET API compatibility level for specified build target.

---

## Declaration

```csharp
Obsolete 


public static void SetApiCompatibilityLevel(BuildTargetGroup buildTargetGroup,
ApiCompatibilityLevel value);
```

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
