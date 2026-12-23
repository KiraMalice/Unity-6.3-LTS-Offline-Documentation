---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings.SwitchActiveBuildTargetAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings.SwitchActiveBuildTargetAsync.html"
source_sha256: f6d11fe28f401ed11bed522e9a54a0cbba6d82a6192d85bd72969b1e8412a5e3
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).SwitchActiveBuildTargetAsync

## Declaration

```csharp
public static bool SwitchActiveBuildTargetAsync(BuildTargetGroup targetGroup,
BuildTarget target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | Build target group. |
| target | Target build platform. |

### Returns

**bool**
True if the build target was successfully switched, false otherwise (for example, if license checks fail, files are missing, or if the user has cancelled the operation via the UI).

### Description

Select a new build target to be active during the next Editor update.

Changes the active build target to the specified build target during the next Editor update.  
  
All script files and assets affected by the current platform settings are recompiled or reimported on the next Editor update when you change the active build target. For information on how to immediately import assets, refer to [SwitchActiveBuildTarget](EditorUserBuildSettings.SwitchActiveBuildTarget.md).  
  
If the given target is a standalone target, calling `SwitchActiveBuildTarget` also affects [EditorUserBuildSettings.selectedStandaloneTarget](EditorUserBuildSettings-selectedStandaloneTarget.md).  
  
This method isn't available when running the Editor in [batch mode](../Manual/EditorCommandLineArguments.md). Changing the build target requires recompiling script code for the given target, which can't be done while script code is executing. This isn't a problem in the Editor, because the operation is deferred to the next Editor update. However, in batch mode the Editor stops after executing the designated script code, so deferring the operation isn't possible. To set the build target to use in batch mode, use the [buildtarget](../Manual/EditorCommandLineArguments.md) command-line argument.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class SwitchPlatformExample : IActiveBuildTargetChanged
{
    [MenuItem("Example/Switch Platform")]
    public static void PerformSwitch()
    {
        // Switch to Windows standalone build.
        EditorUserBuildSettings.SwitchActiveBuildTargetAsync(BuildTargetGroup.Standalone, BuildTarget.StandaloneWindows);
    }

    public int callbackOrder { get { return 0; } }
    public void OnActiveBuildTargetChanged(BuildTarget previousTarget, BuildTarget newTarget)
    {
        Debug.Log("Active platform is now " + newTarget);
    }
}
```
