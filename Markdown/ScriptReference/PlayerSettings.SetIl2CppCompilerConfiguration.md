---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetIl2CppCompilerConfiguration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetIl2CppCompilerConfiguration.html"
source_sha256: 75859813478100227dad4720bc408f7a7001bed4b6d0ee1778d6abde1b0a5231
---

# [PlayerSettings](PlayerSettings.md).SetIl2CppCompilerConfiguration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetIl2CppCompilerConfiguration(Build.NamedBuildTarget buildTarget,
Il2CppCompilerConfiguration configuration);
```

## Declaration

```csharp
Obsolete 


public static void SetIl2CppCompilerConfiguration(BuildTargetGroup targetGroup,
Il2CppCompilerConfiguration configuration);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| targetGroup | Build target group. |
| configuration | Compiler configuration. |

### Description

Sets compiler configuration used when compiling generated C++ code for a particular build target.

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
