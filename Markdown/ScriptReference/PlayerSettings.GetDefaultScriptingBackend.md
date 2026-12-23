---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetDefaultScriptingBackend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetDefaultScriptingBackend.html"
source_sha256: a59af9a26afe42d9a40563312dde7bc34ab497970d45d1c3d00535934813ba40
---

# [PlayerSettings](PlayerSettings.md).GetDefaultScriptingBackend

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static ScriptingImplementation GetDefaultScriptingBackend(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**ScriptingImplementation**
A ScriptingImplementation object that describes the default scripting backend for the build target you select.

### Description

Returns the default [ScriptingImplementation](ScriptingImplementation.md) for the build target you select.

---

## Declaration

```csharp
Obsolete 


public static ScriptingImplementation GetDefaultScriptingBackend(BuildTargetGroup targetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | The platform group to retrieve the scripting backend for. |

### Returns

**ScriptingImplementation**
A ScriptingImplementation object that describes the default scripting backend used on that build target.

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
