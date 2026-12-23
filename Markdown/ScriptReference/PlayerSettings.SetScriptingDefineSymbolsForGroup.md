---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetScriptingDefineSymbolsForGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetScriptingDefineSymbolsForGroup.html"
source_sha256: e9cdf9a30692aebe4447840c2fa52aac55765ec925c1ae4c30a878845e52071a
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).SetScriptingDefineSymbolsForGroup

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 


public static void SetScriptingDefineSymbolsForGroup(BuildTargetGroup targetGroup,
string defines);
```

## Declaration

```csharp
Obsolete 


public static void SetScriptingDefineSymbolsForGroup(BuildTargetGroup targetGroup,
string[] defines);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | The name of the group of devices. |
| defines | Symbols for this group can be passed as an array or as a string separated by semicolons. |

### Description

Deprecated. Use [PlayerSettings.SetScriptingDefineSymbols](PlayerSettings.SetScriptingDefineSymbols.md) instead.

Set user-specified symbols for script compilation for the given build target group.  
  
The second argument, `defines`, is a string of preprocessor values. The values that this string
contains is located in "Scripting Define Symbols". This can be located in the Configuration
section of the PlayerSettings.  
  
Additional resources: [Platform Dependent Compilation](../Manual/platform-dependent-compilation.md).
