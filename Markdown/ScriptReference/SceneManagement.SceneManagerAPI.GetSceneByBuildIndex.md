---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManagerAPI.GetSceneByBuildIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManagerAPI.GetSceneByBuildIndex.html"
source_sha256: 1b53fedcde84b026aeddc89cb5ca8e0859344f2d94afa285e2c0cd61b1b5ae4b
---

# [SceneManagerAPI](SceneManagement.SceneManagerAPI.md).GetSceneByBuildIndex

## Declaration

```csharp
protected SceneManagement.Scene GetSceneByBuildIndex(int buildIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildIndex | Build index as returned by SceneManagement.SceneManagerApi.GetNumScenesInBuildSettings. |

### Returns

**Scene**
A reference to the Scene, if valid. If not, an invalid Scene is returned.

### Description

Override for customizing the behavior of the [SceneManager.GetSceneByBuildIndex](SceneManagement.SceneManager.GetSceneByBuildIndex.md) function.
