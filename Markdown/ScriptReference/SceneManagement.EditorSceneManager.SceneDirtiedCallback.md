---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SceneDirtiedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SceneDirtiedCallback.html"
source_sha256: 2cf4718568e3a5c990f85f2d47a9e43813c19ec41156f55404ccee1882f5d6c6
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SceneDirtiedCallback

## Declaration

```csharp
public delegate void SceneDirtiedCallback(SceneManagement.Scene scene);
```

### Description

Callbacks of this type which have been added to the [sceneDirtied](SceneManagement.EditorSceneManager-sceneDirtied.md) event are called after a Scene changes from being unmodified to being modified.
