---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildTarget.html"
source_sha256: b8ecf541c1419a36877b0680145d3efb34d1be07ea4549927c78f975161b594f
---

# BuildTarget

enumeration

## Declaration

```csharp

```

### Description

Specifies the target platform for a Player or AssetBundle build.

Pass a platform property to `BuildTarget` to specify the target platform to build a Player for. For example, use [BuildTarget.Android](BuildTarget.Android.md) to target the Android platform. At runtime, use `BuildTarget` to identify the currently selected build target. Only actively supported platforms are documented in this list.  
  
**Important**: When targeting Windows, it's recommended to use the `StandaloneWindow64` target unless you specifically need to target devices that use a 32-bit CPU.  
  
Additional resources: [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md), [EditorUserBuildSettings.activeBuildTarget](EditorUserBuildSettings-activeBuildTarget.md), [BuildAssetBundlesParameters.targetPlatform](BuildAssetBundlesParameters-targetPlatform.md).

```csharp
using UnityEditor;

// Build your project on multiple platforms in a single action
public static class BuildAll
{
    [MenuItem("Build/Build All Platforms")]
    public static void BuildAllPlatforms()
    {
        string[] buildScenes = { "Assets/PathToYourScene.unity" };
        string projectName = "MyGame";

        // Build for Windows
        BuildPipeline.BuildPlayer(buildScenes, $"Builds/Windows/{projectName}.exe", BuildTarget.StandaloneWindows64, BuildOptions.None);

        // Build for macOS
        BuildPipeline.BuildPlayer(buildScenes, $"Builds/macOS/{projectName}.app", BuildTarget.StandaloneOSX, BuildOptions.None);

        // Build for Android
        BuildPipeline.BuildPlayer(buildScenes, $"Builds/Android/{projectName}.apk", BuildTarget.Android, BuildOptions.None);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [StandaloneOSX](BuildTarget.StandaloneOSX.md) | Build a macOS standalone.To specify which architecture to use (Intel, ARM or Universal), please use PlayerSettings.SetArchitecture. |
| [StandaloneWindows](BuildTarget.StandaloneWindows.md) | Build a Windows 32-bit standalone. |
| [iOS](BuildTarget.iOS.md) | Build an iOS player. |
| [Android](BuildTarget.Android.md) | Build an Android .apk standalone app. |
| [StandaloneWindows64](BuildTarget.StandaloneWindows64.md) | Build a Windows 64-bit standalone. |
| [WebGL](BuildTarget.WebGL.md) | Build to WebGL platform. |
| [WSAPlayer](BuildTarget.WSAPlayer.md) | Build an Windows Store Apps player. |
| [StandaloneLinux64](BuildTarget.StandaloneLinux64.md) | Build a Linux 64-bit standalone. |
| [PS4](BuildTarget.PS4.md) | Build a PS4 Standalone. |
| [XboxOne](BuildTarget.XboxOne.md) | Build a Xbox One Standalone. |
| [tvOS](BuildTarget.tvOS.md) | Build to Apple's tvOS platform. |
| [Switch](BuildTarget.Switch.md) | Build a Nintendo Switch™ player. |
| [LinuxHeadlessSimulation](BuildTarget.LinuxHeadlessSimulation.md) | Build a LinuxHeadlessSimulation standalone. |
| [GameCoreXboxSeries](BuildTarget.GameCoreXboxSeries.md) | Build an Xbox Series player. |
| [GameCoreXboxOne](BuildTarget.GameCoreXboxOne.md) | Build an Xbox one player. |
| [PS5](BuildTarget.PS5.md) | Build to PlayStation 5 platform. |
| [VisionOS](BuildTarget.VisionOS.md) | Build a visionOS player. |
| [Switch2](BuildTarget.Switch2.md) | Build a Nintendo Switch™ 2 player. |
