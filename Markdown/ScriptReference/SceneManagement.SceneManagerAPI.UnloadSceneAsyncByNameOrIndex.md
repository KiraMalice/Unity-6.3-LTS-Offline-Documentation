---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManagerAPI.UnloadSceneAsyncByNameOrIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManagerAPI.UnloadSceneAsyncByNameOrIndex.html"
source_sha256: 95427eed8ca32a9a0adc85d0d248970a94bd63db954ed8b08304f6c7473c2e2d
---

# [SceneManagerAPI](SceneManagement.SceneManagerAPI.md).UnloadSceneAsyncByNameOrIndex

## Declaration

```csharp
protected AsyncOperation UnloadSceneAsyncByNameOrIndex(string sceneName,
int sceneBuildIndex,
bool immediately,
SceneManagement.UnloadSceneOptions options,
out bool outSuccess);
```

### Description

Override for customizing the behavior of the [SceneManager.UnloadSceneAsync](SceneManagement.SceneManager.UnloadSceneAsync.md) function.
