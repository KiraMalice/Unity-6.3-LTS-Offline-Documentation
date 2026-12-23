---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetIncrementalIl2CppBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetIncrementalIl2CppBuild.html"
source_sha256: 37375411b53c13813d37eb1f69df3ad1d8024d0cf20eb802518e39636aa0a1f6
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).GetIncrementalIl2CppBuild

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static bool GetIncrementalIl2CppBuild(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**bool**
Returns a boolean indicating if a IL2CPP supported build target is set to use incremental builds.

### Description

Gets the value of incremental il2cpp build option.

---

## Declaration

```csharp
Obsolete 


public static bool GetIncrementalIl2CppBuild(BuildTargetGroup targetGroup);
```

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
