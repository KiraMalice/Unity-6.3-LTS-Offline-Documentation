---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.GetActiveScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.GetActiveScene.html"
source_sha256: 72ca7836edbbac1af97822fc4fb89df08946a8de6b6d41ba0d443b39932c5175
---

# [SceneManager](SceneManagement.SceneManager.md).GetActiveScene

## Declaration

```csharp
public static SceneManagement.Scene GetActiveScene();
```

### Returns

**Scene**
The active Scene.

### Description

Gets the currently active Scene.

The currently active Scene is the Scene which will be used as the destination for new GameObjects and the source of current lighting settings. Note that while a Scene is being loaded, new GameObjects created in the [Awake()](MonoBehaviour.Awake.md) and [OnEnable()](MonoBehaviour.OnEnable.md) lifetime callbacks will always be added to the scene being loaded instead of the active scene.
Note the active Scene has no impact on what Scenes are rendered.
Additional resources: [Scene](SceneManagement.Scene.md).

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class GetActiveSceneExample : MonoBehaviour
{
    void Start()
    {
        Scene scene = SceneManager.GetActiveScene();
        Debug.Log("Active Scene is '" + scene.name + "'.");
    }
}
```
