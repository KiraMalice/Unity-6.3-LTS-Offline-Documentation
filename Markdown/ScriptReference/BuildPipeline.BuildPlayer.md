---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPipeline.BuildPlayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPipeline.BuildPlayer.html"
source_sha256: 79d15ccc6f52cbf6ebffb59966cc3c48bbcb57345ba1fa87292f650a9718be56
---

# [BuildPipeline](BuildPipeline.md).BuildPlayer

## Declaration

```csharp
public static Build.Reporting.BuildReport BuildPlayer(BuildPlayerOptions buildPlayerOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildPlayerOptions | Provide various options to control the behavior of [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md). |

### Returns

**BuildReport**
A [BuildReport](Build.Reporting.BuildReport.md) object containing build process information.

### Description

Builds a player.

Use this function to programatically create a build of your project.  
  
Calling this method will invalidate any variables in the editor script that reference GameObjects, so they will need to be reacquired after the call.  
  
Scripts can run at strategic points during the build by implementing one of the supported callback interfaces, for example [BuildPlayerProcessor](Build.BuildPlayerProcessor.md), [IPreprocessBuildWithContext](Build.IPreprocessBuildWithContext.md), [IProcessSceneWithReport](Build.IProcessSceneWithReport.md) and [IPostprocessBuildWithContext](Build.IPostprocessBuildWithContext.md).  
  
Note: Be aware that changes to [scripting symbols](../Manual/platform-dependent-compilation.md) only take effect at the next domain reload, when scripts are recompiled.  
  
This means if you make changes to the defined scripting symbols via code using PlayerSettings.SetDefineSymbolsForGroup without a domain reload before calling this function, those changes won't take effect.  
  
It also means that the built-in scripting symbols defined for the current active target platform (such as UNITY\_STANDALONE\_WIN, or UNITY\_ANDROID) remain in place even if you try to build for a different target platform, which can result in the wrong code being compiled into your build.  
  
Additional resources: [BuildPlayerWindow.DefaultBuildMethods.BuildPlayer](BuildPlayerWindow.DefaultBuildMethods.BuildPlayer.md).

```csharp
using UnityEditor;
using UnityEngine;
using UnityEditor.Build.Reporting;

// Output the build size or a failure depending on BuildPlayer.

public class BuildPlayerExample
{
    [MenuItem("Build/Build iOS")]
    public static void MyBuild()
    {
        BuildPlayerOptions buildPlayerOptions = new BuildPlayerOptions();
        buildPlayerOptions.scenes = new[] { "Assets/Scene1.unity", "Assets/Scene2.unity" };
        buildPlayerOptions.locationPathName = "iOSBuild";
        buildPlayerOptions.target = BuildTarget.iOS;
        buildPlayerOptions.options = BuildOptions.None;

        BuildReport report = BuildPipeline.BuildPlayer(buildPlayerOptions);
        BuildSummary summary = report.summary;

        if (summary.result == BuildResult.Succeeded)
        {
            Debug.Log("Build succeeded: " + summary.totalSize + " bytes");
        }

        if (summary.result == BuildResult.Failed)
        {
            Debug.Log("Build failed");
        }
    }
}
```

---

## Declaration

```csharp
public static Build.Reporting.BuildReport BuildPlayer(BuildPlayerWithProfileOptions buildPlayerWithProfileOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildPlayerWithProfileOptions | Provide various options to control the behavior of [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md) when using a [build profile](Build.Profile.BuildProfile.md). |

### Returns

**BuildReport**
A [BuildReport](Build.Reporting.BuildReport.md) object containing build process information.

### Description

Builds a player from a specific build profile.

```csharp
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEditor.Build.Profile;
using UnityEngine;

public class BuildPlayerWithBuildProfileExample
{
    [MenuItem("Build/Build iOS Demo")]
    public static void MyBuild()
    {
        BuildProfile buildProfile = AssetDatabase.LoadAssetAtPath<BuildProfile>("Assets/Settings/Build Profiles/iOSDemo.asset");
        BuildPlayerWithProfileOptions options = new BuildPlayerWithProfileOptions()
        {
            buildProfile = buildProfile,
            locationPathName = "iOSDemoBuild",
            options = BuildOptions.None,
        };

        BuildReport report = BuildPipeline.BuildPlayer(options);
        BuildSummary summary = report.summary;

        // Output the build size or a failure depending on BuildPlayer.
        if (summary.result == BuildResult.Succeeded)
        {
            Debug.Log("Build succeeded: " + summary.totalSize + " bytes");
        }

        if (summary.result == BuildResult.Failed)
        {
            Debug.Log("Build failed");
        }
    }
}
```

---

## Declaration

```csharp
public static Build.Reporting.BuildReport BuildPlayer(string[] levels,
string locationPathName,
BuildTarget target,
BuildOptions options);
```

## Declaration

```csharp
public static Build.Reporting.BuildReport BuildPlayer(EditorBuildSettingsScene[] levels,
string locationPathName,
BuildTarget target,
BuildOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| levels | The scenes to include in the build. If empty, the build includes only the current open scene. Paths are relative to the project folder, for example `Assets/MyLevels/MyScene.unity`. |
| locationPathName | The path where the application will be built. For information on the platform extensions to include in the path, refer to [Build path requirements for target platforms](../Manual/build-path-requirements.md). |
| target | The [BuildTarget](BuildTarget.md) to build. |
| options | Additional [BuildOptions](BuildOptions.md), like whether to run the built player. |

### Returns

**BuildReport**
A [BuildReport](Build.Reporting.BuildReport.md) object containing build process information.

### Description

Builds a Player. These overloads are still supported, but will be replaced. Please use BuildPlayer([BuildPlayerOptions](BuildPlayerOptions.md) buildPlayerOptions) and BuildPlayer([BuildPlayerWithProfileOptions](BuildPlayerWithProfileOptions.md) buildPlayerWithProfileOptions) instead.
