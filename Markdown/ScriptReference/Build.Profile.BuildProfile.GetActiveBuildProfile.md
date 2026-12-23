---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.GetActiveBuildProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.GetActiveBuildProfile.html"
source_sha256: 635712a66826c1487426b91626cd378a744f06542b947c392a37b8dba207910b
---

# [BuildProfile](Build.Profile.BuildProfile.md).GetActiveBuildProfile

## Declaration

```csharp
public static Build.Profile.BuildProfile GetActiveBuildProfile();
```

### Returns

**BuildProfile**
The active build profile. Returns null when a platform profile is active.

### Description

Gets the active build profile.

This method retrieves the active build profile from the `Build Profiles` pane only. The method returns null if a platform profile from the `Platforms` pane is active instead.  
  
Additional resources: [Platform profile](../Manual/build-profiles.md).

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
