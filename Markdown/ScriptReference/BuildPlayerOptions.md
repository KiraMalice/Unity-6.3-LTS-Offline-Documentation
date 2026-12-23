---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerOptions.html"
source_sha256: 32586d96bf8155f0f0117527ab1be4cc70525d38a31957082b70ae7bda8c71c9
---

# BuildPlayerOptions

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Provide various options to control the behavior of [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md).

Additional resources: [EditorBuildSettings](EditorBuildSettings.md), [BuildPlayerWindow.DefaultBuildMethods.GetBuildPlayerOptions](BuildPlayerWindow.DefaultBuildMethods.GetBuildPlayerOptions.md)

```csharp
using UnityEditor;
using UnityEngine;

public class BuildPlayerOptionsExample
{
    [MenuItem("Build/Log Build Settings")]
    public static void MyBuild()
    {
        // Log some of the current build options retrieved from the Build Settings Window
        BuildPlayerOptions buildPlayerOptions = BuildPlayerWindow.DefaultBuildMethods.GetBuildPlayerOptions(new BuildPlayerOptions());
        Debug.Log("BuildPlayerOptions\n"
            + "Scenes: " + string.Join(",", buildPlayerOptions.scenes) + "\n"
            + "Build location: " + buildPlayerOptions.locationPathName + "\n"
            + "Options: " + buildPlayerOptions.options + "\n"
            + "Target: " + buildPlayerOptions.target);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [assetBundleManifestPath](BuildPlayerOptions-assetBundleManifestPath.md) | The path to an manifest file describing all of the asset bundles used in the build (optional). |
| [extraScriptingDefines](BuildPlayerOptions-extraScriptingDefines.md) | The additional preprocessor defines you can specify while compiling assemblies for the Player. These defines are appended to the existing Scripting Define Symbols list configured in the Player settings. |
| [locationPathName](BuildPlayerOptions-locationPathName.md) | Specifies the path for the application to be built. |
| [options](BuildPlayerOptions-options.md) | The BuildOptions flags to apply when building the Player. |
| [scenes](BuildPlayerOptions-scenes.md) | The Scenes to be included in the build. |
| [subtarget](BuildPlayerOptions-subtarget.md) | The Subtarget to build. |
| [target](BuildPlayerOptions-target.md) | The BuildTarget to build. |
| [targetGroup](BuildPlayerOptions-targetGroup.md) | The BuildTargetGroup to build. |
