---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.GetSceneByBuildIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.GetSceneByBuildIndex.html"
source_sha256: 7c8c964732a3a076903adfe7d1777f2ebe97677ff061909750332a08f32c0f65
---

# [SceneManager](SceneManagement.SceneManager.md).GetSceneByBuildIndex

## Declaration

```csharp
public static SceneManagement.Scene GetSceneByBuildIndex(int buildIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildIndex | Build index as shown in the Build Settings window. |

### Returns

**Scene**
A reference to the Scene, if valid. If not, an invalid Scene is returned.

### Description

Get a Scene struct from a build index.

This method will return a valid Scene if a Scene has been added to the build settings at the given build index AND the Scene is loaded. If it has not been loaded yet the SceneManager cannot return a valid Scene.  
Additional resources: [SceneManager.GetSceneAt](SceneManagement.SceneManager.GetSceneAt.md), SceneUtility.GetBuildIndexBySceneName.
