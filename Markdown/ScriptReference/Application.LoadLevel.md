---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.LoadLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.LoadLevel.html"
source_sha256: fd008141855f5467e53911474f1b5786a0d8ea042771058ba2169048e5939634
---

**Method group is Obsolete**

# [Application](Application.md).LoadLevel

## Declaration

```csharp
Obsolete 


public static void LoadLevel(int index);
```

## Declaration

```csharp
Obsolete 


public static void LoadLevel(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The level to load. |
| name | The name of the level to load. |

### Description

**Note**: This is now obsolete. Use [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md) instead.

Before you can load a level you have to add it to the list of levels used in the game.
Use `File->Build Settings...` in Unity and add the levels you need to the level list there.
MonoBehaviour.OnLevelWasLoaded is called on all active game objects after the level has been loaded.
Refer to [Order of execution for event functions](../Manual/execution-order.md) for more information regarding the calling sequence once a level is loaded.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void LoadHighScoreLevel()
    {
        // Load the level named "HighScore".
        Application.LoadLevel("HighScore");
    }
}
```

When loading a new level all game objects that have been loaded before are destroyed.
If you want to let an object survive when loading a new level, use [Object.DontDestroyOnLoad](Object.DontDestroyOnLoad.md).
Calling LoadLevel will update Application.loadedLevel and Application.loadedLevelName.  
  
**Note:** Actual level change happens in the beginning of the next frame at the Inititialization stage prior to the first [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) call (refer to [Order of execution for event functions](../Manual/execution-order.md)):

- All game objects are being destroyed starting from root objects. OnDisable (if enabled) and OnDestroy callbacks are called for scripts.
- New objects are being initialized. `Awake`, `OnEnable`, `Start` callbacks are called for scripts.

Additional resources: Application.LoadLevelAsync, Application.LoadLevelAdditive, Application.LoadLevelAdditiveAsync.
