---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SceneClosedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SceneClosedCallback.html"
source_sha256: 79518329fea4f33933e2b4c6731f25c56c076e03bf1aa8accc202aba67de4a37
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SceneClosedCallback

## Declaration

```csharp
public delegate void SceneClosedCallback(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene that was closed. |

### Description

Callbacks of this type which have been added to the [sceneClosed](SceneManagement.EditorSceneManager-sceneClosed.md) event are called immediately after the Scene has been closed.
