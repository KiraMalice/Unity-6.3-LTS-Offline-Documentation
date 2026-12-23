---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.GetSceneByPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.GetSceneByPath.html"
source_sha256: c1f4bcaf220982de0dac448f8a7950079f7ea7daf7c22eb30ee16f812efe5538
---

# [SceneManager](SceneManagement.SceneManager.md).GetSceneByPath

## Declaration

```csharp
public static SceneManagement.Scene GetSceneByPath(string scenePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scenePath | Path of the Scene. Should be relative to the project folder. Like: "Assets/MyScenes/MyScene.unity". |

### Returns

**Scene**
A reference to the Scene, if valid. If not, an invalid Scene is returned.

### Description

Searches all Scenes loaded for a Scene that has the given asset path.
