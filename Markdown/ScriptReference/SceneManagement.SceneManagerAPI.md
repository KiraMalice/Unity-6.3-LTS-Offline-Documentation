---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManagerAPI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManagerAPI.html"
source_sha256: 027e2900140cac74bd2a0087ea71f56b38056b603d36245ac67fb88ecfae00f9
---

# SceneManagerAPI

class in
UnityEngine.SceneManagement

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides a mechanism to override specific [SceneManager](SceneManagement.SceneManager.md) methods.

Derive from this base class to provide alternative implementations to the C# behavior of specific [SceneManager](SceneManagement.SceneManager.md) methods.  
  
**Warning:** The SceneManagerAPI class is intended for advanced usage.
Only a single implementation can be active at a time (via [SceneManagerAPI.overrideAPI](SceneManagement.SceneManagerAPI-overrideAPI.md)), so its usage could conflict with any other code attempting to use the same mechanism.  
  
The example detects when scene loading is done by index, and logs a warning to switch to loading by scene path.

```csharp
using UnityEngine;
using Debug = UnityEngine.Debug;
using UnityEngine.SceneManagement;

public class SceneIndexLogger : SceneManagerAPI
{
    [RuntimeInitializeOnLoadMethod]
    static void OnRuntimeMethodLoad()
    {
        SceneManagerAPI.overrideAPI = new SceneIndexLogger();
    }

    protected override int GetNumScenesInBuildSettings()
    {
        Debug.LogWarning("SceneManager.GetNumScenesInBuildSettings() called, please load scenes by path to avoid issues when scenes are reordered.");
        return base.GetNumScenesInBuildSettings();
    }

    protected override Scene GetSceneByBuildIndex(int buildIndex)
    {
        Debug.Log($"SceneManager.GetSceneByBuildIndex(buildIndex = {buildIndex}) called, please load scenes by path to avoid issues when scenes are reordered.");
        return base.GetSceneByBuildIndex(buildIndex);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [overrideAPI](SceneManagement.SceneManagerAPI-overrideAPI.md) | The specific SceneManagerAPI instance to use to handle overridden SceneManager methods. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetNumScenesInBuildSettings](SceneManagement.SceneManagerAPI.GetNumScenesInBuildSettings.md) | Override for customizing the behavior of the SceneManager.sceneCountInBuildSettings function. |
| [GetSceneByBuildIndex](SceneManagement.SceneManagerAPI.GetSceneByBuildIndex.md) | Override for customizing the behavior of the SceneManager.GetSceneByBuildIndex function. |
| [LoadFirstScene](SceneManagement.SceneManagerAPI.LoadFirstScene.md) | Override for customizing the behavior of loading the first Scene in a stub player build. |
| [LoadSceneAsyncByNameOrIndex](SceneManagement.SceneManagerAPI.LoadSceneAsyncByNameOrIndex.md) | Override for customizing the behavior of the SceneManager.LoadScene and SceneManager.LoadSceneAsync functions. |
| [UnloadSceneAsyncByNameOrIndex](SceneManagement.SceneManagerAPI.UnloadSceneAsyncByNameOrIndex.md) | Override for customizing the behavior of the SceneManager.UnloadSceneAsync function. |
