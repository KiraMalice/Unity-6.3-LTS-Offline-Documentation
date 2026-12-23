---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SceneClosingCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SceneClosingCallback.html"
source_sha256: d59f546f62b7e832f0f5af85af8f37992d51fc814e80712152a150890855a588
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SceneClosingCallback

## Declaration

```csharp
public delegate void SceneClosingCallback(SceneManagement.Scene scene,
bool removingScene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene that is going to be closed. |
| removingScene | Whether or not the Scene is also going to be removed from the Scene Manager after closing. If true the Scene is removed after closing. |

### Description

Callbacks of this type which have been added to the [sceneClosing](SceneManagement.EditorSceneManager-sceneClosing.md) event are called just before a Scene is closed.
