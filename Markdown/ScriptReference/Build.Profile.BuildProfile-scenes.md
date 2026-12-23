---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile-scenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile-scenes.html"
source_sha256: 81f3020d3fe3f14494b219e3488836ead4698f259f69449c71d5988b022c990e
---

# [BuildProfile](Build.Profile.BuildProfile.md).scenes

## Declaration

```csharp
public EditorBuildSettingsScene[] scenes;
```

### Description

The list of scenes specified in the build profile.

These scenes will be included in the build only if the build profile is active and `overrideGlobalScenes` is `true`. Additional resources: [EditorBuildSettingsScene](EditorBuildSettingsScene.md), [BuildProfile.overrideGlobalScenes](Build.Profile.BuildProfile-overrideGlobalScenes.md), [BuildProfile.GetScenesForBuild](Build.Profile.BuildProfile.GetScenesForBuild.md).
