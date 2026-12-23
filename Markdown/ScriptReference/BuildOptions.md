---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildOptions.html"
source_sha256: 755453b967128f7a0a0c3472b4f17804f762cf22b0d9d6746f8d24b6dfd85ee7
---

# BuildOptions

enumeration

## Declaration

```csharp

```

### Description

Options to configure a build. You can combine multiple build options together.

Additional resources: [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md).

```csharp
using UnityEditor;
using UnityEngine;

public class EditorExample : MonoBehaviour
{
    [MenuItem("Build/Build scripts")]
    public static void MyBuild()
    {
        BuildPlayerOptions buildPlayerOptions = new BuildPlayerOptions();
        buildPlayerOptions.scenes = new[] { "Assets/scene.unity" };
        buildPlayerOptions.locationPathName = "scriptBuilds";
        buildPlayerOptions.target = BuildTarget.StandaloneOSX;

        // use these options for a development and strict mode build
        buildPlayerOptions.options = BuildOptions.Development | BuildOptions.StrictMode;

        BuildPipeline.BuildPlayer(buildPlayerOptions);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](BuildOptions.None.md) | Perform the specified build without any special settings or extra tasks. |
| [Development](BuildOptions.Development.md) | Build a development version of the Player. |
| [AutoRunPlayer](BuildOptions.AutoRunPlayer.md) | Run the built Player. |
| [ShowBuiltPlayer](BuildOptions.ShowBuiltPlayer.md) | Show the built Player. |
| [BuildAdditionalStreamedScenes](BuildOptions.BuildAdditionalStreamedScenes.md) | For internal use |
| [AcceptExternalModificationsToPlayer](BuildOptions.AcceptExternalModificationsToPlayer.md) | Appends to an existing Xcode (iOS) project during the build process. |
| [CleanBuildCache](BuildOptions.CleanBuildCache.md) | Clear all cached build results, resulting in a full rebuild of all scripts and all player data. |
| [ConnectWithProfiler](BuildOptions.ConnectWithProfiler.md) | Start the Player with a connection to the Profiler in the Editor. |
| [AllowDebugging](BuildOptions.AllowDebugging.md) | Allow script debuggers to attach to the Player remotely. You can debug your scripts only if you use BuildOptions.Development. |
| [SymlinkSources](BuildOptions.SymlinkSources.md) | Symlink sources when generating the project. This is useful if you're changing source files inside the generated project and want to bring the changes back into your Unity project or a package. |
| [UncompressedAssetBundle](BuildOptions.UncompressedAssetBundle.md) | Don't compress the data when creating the asset bundle. |
| [ConnectToHost](BuildOptions.ConnectToHost.md) | Sets the Player to connect to the Editor. |
| [CustomConnectionID](BuildOptions.CustomConnectionID.md) | Determines if the player should be using the custom connection ID. |
| [BuildScriptsOnly](BuildOptions.BuildScriptsOnly.md) | Only build the scripts in a project. |
| [PatchPackage](BuildOptions.PatchPackage.md) | Patch a Development app package rather than completely rebuilding it.Supported only on Android platform. |
| [ForceEnableAssertions](BuildOptions.ForceEnableAssertions.md) | Include assertions in the build. By default, the assertions are only included in development builds. |
| [CompressWithLz4](BuildOptions.CompressWithLz4.md) | Use chunk-based LZ4 compression when building the Player. |
| [CompressWithLz4HC](BuildOptions.CompressWithLz4HC.md) | Use chunk-based LZ4 high-compression when building the Player. |
| [StrictMode](BuildOptions.StrictMode.md) | Prevent the build from succeeding if any errors are reported during the build process. |
| [IncludeTestAssemblies](BuildOptions.IncludeTestAssemblies.md) | Build will include Assemblies for testing. |
| [NoUniqueIdentifier](BuildOptions.NoUniqueIdentifier.md) | Will force the buildGUID to all zeros. |
| [WaitForPlayerConnection](BuildOptions.WaitForPlayerConnection.md) | Sets the Player to wait for player connection on player start. |
| [EnableCodeCoverage](BuildOptions.EnableCodeCoverage.md) | Enables code coverage. You can use this as a complimentary way of enabling code coverage on platforms that do not support command line arguments. |
| [EnableDeepProfilingSupport](BuildOptions.EnableDeepProfilingSupport.md) | Enables Deep Profiling support in the Player. |
| [DetailedBuildReport](BuildOptions.DetailedBuildReport.md) | Generates detailed information in the BuildReport. |
