---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SceneSavedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SceneSavedCallback.html"
source_sha256: 9401e6a165217496adfde0afaac85442c2d1e3692c6c41d6827a14c8c26181d0
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SceneSavedCallback

## Declaration

```csharp
public delegate void SceneSavedCallback(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene that was saved. |

### Description

Callbacks of this type which have been added to the [sceneSaved](SceneManagement.EditorSceneManager-sceneSaved.md) event are called after a Scene has been saved.
