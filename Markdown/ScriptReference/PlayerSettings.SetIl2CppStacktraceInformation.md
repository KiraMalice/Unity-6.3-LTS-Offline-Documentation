---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetIl2CppStacktraceInformation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetIl2CppStacktraceInformation.html"
source_sha256: 04222da457cd227a70f51d9bb415cfc73c5765b0f9482ed4ddaaef7caa92721c
---

# [PlayerSettings](PlayerSettings.md).SetIl2CppStacktraceInformation

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetIl2CppStacktraceInformation(Build.NamedBuildTarget buildTarget,
Il2CppStacktraceInformation option);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| option | Stack trace information option. |

### Description

Sets stack trace information option for il2cpp builds for the build target you specify.
