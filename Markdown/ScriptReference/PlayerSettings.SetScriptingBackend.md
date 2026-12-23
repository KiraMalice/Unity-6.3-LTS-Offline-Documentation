---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetScriptingBackend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetScriptingBackend.html"
source_sha256: 8ede533384c17a240780da79ec08b989d936bfa4dd907da63ac413abd54cb3fb
---

# [PlayerSettings](PlayerSettings.md).SetScriptingBackend

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetScriptingBackend(Build.NamedBuildTarget buildTarget,
ScriptingImplementation backend);
```

## Declaration

```csharp
Obsolete 


public static void SetScriptingBackend(BuildTargetGroup targetGroup,
ScriptingImplementation backend);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| backend | The [ScriptingImplementation](ScriptingImplementation.md). |

### Description

Sets the scripting framework for a given build target.

Sets the scripting framework that Unity will use for a specific build target. Sets either IL2CPP, Mono, or .NET as the backend scripting framework.  
  
BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
