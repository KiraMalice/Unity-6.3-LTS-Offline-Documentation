---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetAdditionalCompilerArguments.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetAdditionalCompilerArguments.html"
source_sha256: 5db5e98f03954d65466c907aec31e7fce30460ab38f3522ebae196931a666b26
---

# [PlayerSettings](PlayerSettings.md).GetAdditionalCompilerArguments

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string[] GetAdditionalCompilerArguments(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md) to get the compiler arguments for. |

### Returns

**string[]**
Returns an array with the compiler arguments associated with a [NamedBuildTarget](Build.NamedBuildTarget.md).

### Description

Gets an array of additional compiler arguments set for a specific [NamedBuildTarget](Build.NamedBuildTarget.md).

Additional resources: [AdditionalCompilerArguments](Compilation.ScriptCompilerOptions.AdditionalCompilerArguments.md).
