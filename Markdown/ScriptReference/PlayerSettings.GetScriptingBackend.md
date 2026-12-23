---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetScriptingBackend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetScriptingBackend.html"
source_sha256: 307a1a3a321507d396fcbde7bf2494232c119373bb1c4daf3f271a35a47338c9
---

# [PlayerSettings](PlayerSettings.md).GetScriptingBackend

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static ScriptingImplementation GetScriptingBackend(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**ScriptingImplementation**
Returns IL2CPP, Mono or .NET scripting backends.

### Description

Gets the scripting framework for the build target you select.

---

## Declaration

```csharp
Obsolete 


public static ScriptingImplementation GetScriptingBackend(BuildTargetGroup targetGroup);
```

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
