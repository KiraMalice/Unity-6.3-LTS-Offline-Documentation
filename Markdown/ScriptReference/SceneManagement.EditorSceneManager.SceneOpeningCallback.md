---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SceneOpeningCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SceneOpeningCallback.html"
source_sha256: 0d8342d06c047f2312ec026c8c19082ac9a5a8c5376e7c4c2fdc98708219a989
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SceneOpeningCallback

## Declaration

```csharp
public delegate void SceneOpeningCallback(string path,
SceneManagement.OpenSceneMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path of the Scene to be opened. This is relative to the Project path. |
| mode | Mode that is used when opening the Scene. |

### Description

Callbacks of this type which have been added to the [sceneOpening](SceneManagement.EditorSceneManager-sceneOpening.md) event are called just before opening a Scene.
