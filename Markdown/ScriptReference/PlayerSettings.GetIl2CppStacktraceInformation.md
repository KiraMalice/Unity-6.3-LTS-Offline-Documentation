---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetIl2CppStacktraceInformation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetIl2CppStacktraceInformation.html"
source_sha256: 149926c0f9b7e383f316be2c8eecda25d69f4cb6c410f6214cfe7b238110e761
---

# [PlayerSettings](PlayerSettings.md).GetIl2CppStacktraceInformation

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static Il2CppStacktraceInformation GetIl2CppStacktraceInformation(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**Il2CppStacktraceInformation**
Returns stack trace information option.

### Description

Gets stack trace information option for il2cpp builds for the build target you specify.
