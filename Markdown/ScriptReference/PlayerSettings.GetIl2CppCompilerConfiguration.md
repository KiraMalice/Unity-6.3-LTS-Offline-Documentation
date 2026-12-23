---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetIl2CppCompilerConfiguration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetIl2CppCompilerConfiguration.html"
source_sha256: 19eebe2e5ecfe2d235d2547e5c86788ab2dad2cc0ae00cfc3a47fb9fe225172a
---

# [PlayerSettings](PlayerSettings.md).GetIl2CppCompilerConfiguration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static Il2CppCompilerConfiguration GetIl2CppCompilerConfiguration(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**Il2CppCompilerConfiguration**
Returns compiler configuration.

### Description

Gets compiler configuration used when compiling generated C++ code for the build target you specify.

---

## Declaration

```csharp
Obsolete 


public static Il2CppCompilerConfiguration GetIl2CppCompilerConfiguration(BuildTargetGroup targetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | Build target group. |

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
