---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.NewSceneCreatedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.NewSceneCreatedCallback.html"
source_sha256: 99879aac8f275b9568a92ae906318dcbdb61d95c9c9d427dc1aba62db8b484ae
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).NewSceneCreatedCallback

## Declaration

```csharp
public delegate void NewSceneCreatedCallback(SceneManagement.Scene scene,
SceneManagement.NewSceneSetup setup,
SceneManagement.NewSceneMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene that was created. |
| setup | The setup mode used when creating the Scene. |
| mode | The mode used for creating the Scene. |

### Description

Callbacks of this type which have been added to the [newSceneCreated](SceneManagement.EditorSceneManager-newSceneCreated.md) event are called after a new Scene has been created.
