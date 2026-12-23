---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetAdditionalCompilerArgumentsForGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetAdditionalCompilerArgumentsForGroup.html"
source_sha256: 2d4413640d867e4f7f8ffd1fe18da7a2d7057a0a86eade1c1418e137c477e893
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).SetAdditionalCompilerArgumentsForGroup

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static void SetAdditionalCompilerArgumentsForGroup(BuildTargetGroup targetGroup,
string[] additionalCompilerArguments);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | The [BuildTargetGroup](BuildTargetGroup.md) to set the additional compiler arguments for. |
| additionalCompilerArguments | An array of the additional compiler arguments. |

### Description

BuildTargetGroup is marked for deprecation in the future. Use [PlayerSettings.SetAdditionalCompilerArguments](PlayerSettings.SetAdditionalCompilerArguments.md) instead.

Sets additional compiler arguments for a [BuildTargetGroup](BuildTargetGroup.md).  
  
Additional resources: [AdditionalCompilerArguments](Compilation.ScriptCompilerOptions.AdditionalCompilerArguments.md).
