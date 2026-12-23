---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-applicationIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-applicationIdentifier.html"
source_sha256: 56e4356d73b1bd092df78ef2bd72aad9b0eb24751c1e0fdbca595a1b2171c842
---

# [PlayerSettings](PlayerSettings.md).applicationIdentifier

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string applicationIdentifier;
```

### Description

The application identifier for the currently selected build target.

Currently supported by Android, iOS, tvOS and macOS.  
 **Changing this only sets the identifier for the currently active platform.** Use [PlayerSettings.SetApplicationIdentifier](PlayerSettings.SetApplicationIdentifier.md) and [PlayerSettings.GetApplicationIdentifier](PlayerSettings.GetApplicationIdentifier.md) to set and retrieve it for a specific platform. [EditorUserBuildSettings.SwitchActiveBuildTarget](EditorUserBuildSettings.SwitchActiveBuildTarget.md) can be used to set the active platform while running the editor, but does not work in batch mode. If running the editor from batch mode you can change the active platform by launching it with this [argument](../Manual/CommandLineArguments.md): '-buildTarget platform'.
