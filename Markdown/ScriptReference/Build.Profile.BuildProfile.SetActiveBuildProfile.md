---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.SetActiveBuildProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.SetActiveBuildProfile.html"
source_sha256: 05fc468d4140111a4ac72f360b6c70a17c7a45172d73a000917cf88f62be2941
---

# [BuildProfile](Build.Profile.BuildProfile.md).SetActiveBuildProfile

## Declaration

```csharp
public static void SetActiveBuildProfile(Build.Profile.BuildProfile buildProfile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildProfile | The build profile to be set as the active build profile. When the value is null, Unity sets the platform profile as active. |

### Description

Sets the active build profile.

This method updates the active build profile in Unity. When you switch to a build profile that targets a non-active platform, this function reimports assets affected by the target platform settings and then returns. All script files will be compiled on the next Editor update.  
  
 **Note:** This method isn't available to set build profiles that target a non-active platform when running the Editor in [batch mode](../Manual/EditorCommandLineArguments.md). Changing the platform requires recompiling script code for the given platform, which can't be done while script code is executing. This isn't a problem in the Editor as the operation is deferred to the next Editor update. However, in batch mode the Editor will stop after executing the designated script code, so deferring the operation isn't possible. To set a build profile that targets a non-active platform in batch mode, use the [activeBuildProfile](../Manual/EditorCommandLineArguments.md) command-line argument.  
  
 Additional resources: [Platform profile](../Manual/build-profiles.md), [BuildProfile.GetActiveBuildProfile](Build.Profile.BuildProfile.GetActiveBuildProfile.md), [AssetDatabase.LoadAssetAtPath](AssetDatabase.LoadAssetAtPath.md).

```csharp
using UnityEditor;
using UnityEditor.Build.Profile;

public static class Builder
{
    [MenuItem("Build/Build Active Profile")]
    public static void BuildActiveProfile()
    {
        var options = new BuildPlayerWithProfileOptions
        {
            buildProfile = BuildProfile.GetActiveBuildProfile(),
            locationPathName = "Builds/MyBuild"
        };

        BuildPipeline.BuildPlayer(options);
    }

    [MenuItem("Build/Set macOS Build Profile")]
    public static void SetActiveBuildProfile()
    {
        var specificBuildProfile = AssetDatabase.LoadAssetAtPath<BuildProfile>(
            "Assets/Settings/Build Profiles/macOS.asset"
        );
        BuildProfile.SetActiveBuildProfile(specificBuildProfile);
    }
}
```
