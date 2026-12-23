---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetScriptingDefineSymbols.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetScriptingDefineSymbols.html"
source_sha256: 43e481da51dd89e602e0bc78f7161ac4cd64b94188bdb4a3566e7064dcadc2ff
---

# [PlayerSettings](PlayerSettings.md).SetScriptingDefineSymbols

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetScriptingDefineSymbols(Build.NamedBuildTarget buildTarget,
string defines);
```

## Declaration

```csharp
public static void SetScriptingDefineSymbols(Build.NamedBuildTarget buildTarget,
string[] defines);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| defines | Symbols for this build target are passed as an array or as a string separated by semicolons. |

### Description

Set user-specified symbols for script compilation for the given build target.

To see defines string values go to Edit > Project Settings > Player Settings > Scripting Compilation > Scripting Define Symbols.  
  
Additional resources: [Platform Dependent Compilation](../Manual/platform-dependent-compilation.md).
