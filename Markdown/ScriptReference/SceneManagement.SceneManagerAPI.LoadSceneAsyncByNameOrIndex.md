---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManagerAPI.LoadSceneAsyncByNameOrIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManagerAPI.LoadSceneAsyncByNameOrIndex.html"
source_sha256: d84b21a38c8d5c408a28cbcaabc8d573973e62d36ed1a217eb832cce5e88503d
---

# [SceneManagerAPI](SceneManagement.SceneManagerAPI.md).LoadSceneAsyncByNameOrIndex

## Declaration

```csharp
protected AsyncOperation LoadSceneAsyncByNameOrIndex(string sceneName,
int sceneBuildIndex,
SceneManagement.LoadSceneParameters parameters,
bool mustCompleteNextFrame);
```

### Description

Override for customizing the behavior of the [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md) and [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) functions.
