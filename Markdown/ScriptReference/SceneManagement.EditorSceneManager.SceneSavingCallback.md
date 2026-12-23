---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SceneSavingCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SceneSavingCallback.html"
source_sha256: e1b4727809ae84101862abc3ff8146bb279a7e10d7113956f9da63cc9218f867
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SceneSavingCallback

## Declaration

```csharp
public delegate void SceneSavingCallback(SceneManagement.Scene scene,
string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene to be saved. |
| path | The path to which the Scene is saved. |

### Description

Callbacks of this type which have been added to the [sceneSaving](SceneManagement.EditorSceneManager-sceneSaving.md) event are called just before the Scene is saved.
