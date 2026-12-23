---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetAdditionalCompilerArgumentsForGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetAdditionalCompilerArgumentsForGroup.html"
source_sha256: 83d6e8a21763d19496bcbd13ee7aa8ef97d64b6c24616c897c706e7386ef5415
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).GetAdditionalCompilerArgumentsForGroup

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static string[] GetAdditionalCompilerArgumentsForGroup(BuildTargetGroup targetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | The [BuildTargetGroup](BuildTargetGroup.md) to get the compiler arguments for. |

### Returns

**string[]**
Returns an array with the compiler arguments associated with a [BuildTargetGroup](BuildTargetGroup.md).

### Description

BuildTargetGroup is marked for deprecation in the future. Use [PlayerSettings.GetAdditionalCompilerArguments](PlayerSettings.GetAdditionalCompilerArguments.md) instead.

Gets an array of additional compiler arguments set for a specific [BuildTargetGroup](BuildTargetGroup.md).  
  
Additional resources: [AdditionalCompilerArguments](Compilation.ScriptCompilerOptions.AdditionalCompilerArguments.md).
