---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SceneOpenedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SceneOpenedCallback.html"
source_sha256: cbbb7b6244085467f38d79590c6d3b44aac21dc5fdf487be07f3cb149eecf941
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SceneOpenedCallback

## Declaration

```csharp
public delegate void SceneOpenedCallback(SceneManagement.Scene scene,
SceneManagement.OpenSceneMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene that was opened. |
| mode | The mode used to open the Scene. |

### Description

Callbacks of this type which have been added to the [sceneOpened](SceneManagement.EditorSceneManager-sceneOpened.md) event are called after a Scene has been opened.
