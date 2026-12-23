---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetScriptingDefineSymbols.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetScriptingDefineSymbols.html"
source_sha256: 500f46a85c154e62002c8ddc8873c66ad5073f4a8b5995bd99395e3cf317432b
---

# [PlayerSettings](PlayerSettings.md).GetScriptingDefineSymbols

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string GetScriptingDefineSymbols(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Description

Gets the array of symbols for script compilation for the build target you select. Symbols are semicolon-separated. For example, "SYMBOL1;SYMBOL2".

This method returns only the symbols stored in the Player settings. It doesn't include the symbols that an active build profile adds through [BuildProfile.scriptingDefines](Build.Profile.BuildProfile-scriptingDefines.md).  
  
Unity compiles scripts against both sets of symbols. To get the symbols that the active build profile contributes, read [BuildProfile.scriptingDefines](Build.Profile.BuildProfile-scriptingDefines.md) on that profile.

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEngine;

public class GetScriptingDefineSymbolsExample
{
    [MenuItem("Tools/Log Scripting Define Symbols")]
    static void LogScriptingDefineSymbols()
    {
        // Using built-in constants.
        string standaloneDefines = PlayerSettings.GetScriptingDefineSymbols(NamedBuildTarget.Standalone);
        UnityEngine.Debug.Log("Standalone: " + standaloneDefines);

        // Migrating from BuildTargetGroup.
        NamedBuildTarget namedTarget = NamedBuildTarget.FromBuildTargetGroup(BuildTargetGroup.Android);
        string androidDefines = PlayerSettings.GetScriptingDefineSymbols(namedTarget);
        UnityEngine.Debug.Log("Android: " + androidDefines);
    }
}
```

---

## Declaration

```csharp
public static void GetScriptingDefineSymbols(Build.NamedBuildTarget buildTarget,
out string[] defines);
```

### Description

Gets the array of user-specified symbols for script compilation for the build target you select.

This overload returns only the symbols stored in the Player settings. It doesn't include the symbols that an active build profile adds through [BuildProfile.scriptingDefines](Build.Profile.BuildProfile-scriptingDefines.md).
