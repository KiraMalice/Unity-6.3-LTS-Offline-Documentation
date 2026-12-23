---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorBuildSettingsScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorBuildSettingsScene.html"
source_sha256: 3813d1139eaf05781d233cf9dc7e3ab47921ea5f27da3f2b7af010bed519af16
---

# EditorBuildSettingsScene

class in
UnityEditor

## Declaration

```csharp

```

### Description

Represents entries in the Scenes list, as displayed in the [Build Profiles](../Manual/BuildSettings.md) window.

This class contains the path of a Scene and an enabled flag that indicates whether the Scene is enabled in the Build Profiles window or not.  
  
You can use this class in combination with [EditorBuildSettings.scenes](EditorBuildSettings-scenes.md) to populate the list of Scenes to include in the build via script. This is useful when you create custom editor scripts to automate your build pipeline.  
  
See [EditorBuildSettings.scenes](EditorBuildSettings-scenes.md) for an example script.
Additional resources: [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md).

### Properties

| Property | Description |
| --- | --- |
| [enabled](EditorBuildSettingsScene-enabled.md) | Whether this Scene is enabled for inclusion in the build. |
| [path](EditorBuildSettingsScene-path.md) | The file path of the Scene. |
