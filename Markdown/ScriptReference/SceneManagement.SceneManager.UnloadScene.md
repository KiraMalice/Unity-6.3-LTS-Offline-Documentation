---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.UnloadScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.UnloadScene.html"
source_sha256: 7e6b692e39482ca4e3db2305431b01ce327ba604999f95ca64e83120199062a0
---

**Method group is Obsolete**

# [SceneManager](SceneManagement.SceneManager.md).UnloadScene

## Declaration

```csharp
Obsolete 


public static bool UnloadScene(int sceneBuildIndex);
```

## Declaration

```csharp
Obsolete 


public static bool UnloadScene(string sceneName);
```

## Declaration

```csharp
Obsolete 


public static bool UnloadScene(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneBuildIndex | Index of the Scene in the Build Settings to unload. |
| sceneName | Name or path of the Scene to unload. |
| scene | Scene to unload. |

### Returns

**bool**
Returns true if the Scene is unloaded.

### Description

Destroys all GameObjects associated with the given Scene and removes the Scene from the SceneManager.

**Note:** It is not recommended to use this function but instead use [UnloadSceneAsync](SceneManagement.SceneManager.UnloadSceneAsync.md).  
  
**Warning**: This cannot be called during various physics and visibility callbacks like OnTriggerEnter or OnBecameVisible. This limitation is the reason this function is not recommended to use.  
  
The given Scene name can either be the full Scene path, the path shown in the Build Settings window or just the Scene name. If only the Scene name is given this will load the first Scene in the list that matches. If you have multiple Scenes with same name but different paths, you should use the full Scene path.
Examples of supported formats:  
`"Scene1"`  
`"Scene2"`  
`"Scenes/Scene3"`  
`"Scenes/Others/Scene3"`  
`"Assets/scenes/others/scene3.unity"`  
  
**Note:** sceneName is case insensitive.
  
**Note:** Assets are currently not unloaded, in order to free up asset memory call Resources.UnloadAllUnusedAssets.
