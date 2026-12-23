---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetIncrementalIl2CppBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetIncrementalIl2CppBuild.html"
source_sha256: 71f4e8014e611b3a5567d46ba11b98db47853d81376f543b0f62ef687e847a50
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).SetIncrementalIl2CppBuild

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static void SetIncrementalIl2CppBuild(Build.NamedBuildTarget buildTarget,
bool enabled);
```

## Declaration

```csharp
Obsolete 


public static void SetIncrementalIl2CppBuild(BuildTargetGroup targetGroup,
bool enabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Description

Sets incremental build flag.

Sets a boolean flag indicating a IL2CPP supported build target is going to use incremental builds.  
  
BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
