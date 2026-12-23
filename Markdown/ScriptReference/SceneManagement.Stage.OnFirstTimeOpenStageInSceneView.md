---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Stage.OnFirstTimeOpenStageInSceneView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Stage.OnFirstTimeOpenStageInSceneView.html"
source_sha256: 012f17e8329ee0b0168d01369fb1c7ededd4b5caf4eb793b8ec7e46edb875bbc
---

# [Stage](SceneManagement.Stage.md).OnFirstTimeOpenStageInSceneView

## Declaration

```csharp
protected void OnFirstTimeOpenStageInSceneView(SceneView sceneView);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneView | The Scene view the Stage is opened in. |

### Description

Unity calls this method the first time a Stage is opened for a specific Asset, for a specific Scene view.

Classes that inherit from Stage can implement this method to configure the Scene view in a suitable way for this Stage.
