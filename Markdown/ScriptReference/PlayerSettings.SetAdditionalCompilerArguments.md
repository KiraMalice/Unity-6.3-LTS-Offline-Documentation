---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetAdditionalCompilerArguments.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetAdditionalCompilerArguments.html"
source_sha256: a8362af7b4b1c16a78ab1e3148da10636f2ba7bfaff723cc8d94a5aa9dacdf02
---

# [PlayerSettings](PlayerSettings.md).SetAdditionalCompilerArguments

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetAdditionalCompilerArguments(Build.NamedBuildTarget buildTarget,
string[] additionalCompilerArguments);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| additionalCompilerArguments | An array of the additional compiler arguments. |

### Description

Sets additional compiler arguments for a build target.

Additional resources: [AdditionalCompilerArguments](Compilation.ScriptCompilerOptions.AdditionalCompilerArguments.md).
