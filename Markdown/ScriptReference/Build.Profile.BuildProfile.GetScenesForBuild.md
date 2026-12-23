---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.GetScenesForBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.GetScenesForBuild.html"
source_sha256: 3fba41acd24c091d02ec2d97cada2f06d1e12a20d5bfe066478f91c4b786c51a
---

# [BuildProfile](Build.Profile.BuildProfile.md).GetScenesForBuild

## Declaration

```csharp
public EditorBuildSettingsScene[] GetScenesForBuild();
```

### Returns

**EditorBuildSettingsScene[]**
The list of scenes used when building with the build profile. If the build profile is overriding the global scenes, returns the scenes specified in the build profile. Otherwise, returns the global scenes.

### Description

Obtains the list of scenes used when building with the build profile.

Additional resources: [BuildProfile.overrideGlobalScenes](Build.Profile.BuildProfile-overrideGlobalScenes.md), [BuildProfile.scenes](Build.Profile.BuildProfile-scenes.md), [EditorBuildSettings.globalScenes](EditorBuildSettings-globalScenes.md).
