---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildOptions.DetailedBuildReport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildOptions.DetailedBuildReport.html"
source_sha256: 63ffad68e78f504ceeef9964fb94dfab728bbf8c9b2c27f129331878c9ba2077
---

# [BuildOptions](BuildOptions.md).DetailedBuildReport

## Declaration

```csharp

```

### Description

Generates detailed information in the [BuildReport](Build.Reporting.BuildReport.md).

The BuildReport object returned by [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md) will contain additional data about build times and contents. This might lead to slightly longer build time, typically by a few percents.  
  
The following script example illustrates how to use `DetailedBuildReport` when building a Player. Create a project and add the script under Assets/Editor.

```csharp
using UnityEditor;
using UnityEngine;

public class DetailedBuildReportExample : MonoBehaviour
{
    [MenuItem("Build/DetailedBuildReport example")]
    public static void MyBuild()
    {
        BuildPlayerOptions buildPlayerOptions = new BuildPlayerOptions();
        buildPlayerOptions.scenes = new[] { "Assets/scene.unity" };
        buildPlayerOptions.locationPathName = "DetailedReportBuild/MyGame.exe";
        buildPlayerOptions.target = BuildTarget.StandaloneWindows64;

        buildPlayerOptions.options = BuildOptions.DetailedBuildReport;

        var buildReport = BuildPipeline.BuildPlayer(buildPlayerOptions);
    }
}
```

1. Run the `Build/DetailedBuildReport` scripts example.
2. Access the information about the build process in the `buildReport` variable which you can process using the [BuildReport](Build.Reporting.BuildReport.md) API.
3. Refer to the [Build Report Inspector source script](https://github.com/Unity-Technologies/BuildReportInspector)  to find illustrations on how to query the [BuildReport](Build.Reporting.BuildReport.md) API.
