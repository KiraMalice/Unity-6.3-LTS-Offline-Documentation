---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Scene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Scene.html"
source_sha256: cfa10591083ddd94cf9f1db2684e4a622977eccdd9c1b055a11bf5bc7ff2cb19
---

# Scene

struct in
UnityEngine.SceneManagement

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The runtime data structure for a scene.

This object can be used to query information about a scene, and as an input to various scene manipulation functions in [SceneManager](SceneManagement.SceneManager.md) and [EditorSceneManager](SceneManagement.EditorSceneManager.md). To query the [PhysicsScene](PhysicsScene.md) that is assigned to the scene, use the [PhysicsSceneExtensions.GetPhysicsScene](PhysicsSceneExtensions.GetPhysicsScene.md) method.  
  
The following script prints some information about the currently loaded scene, creates and switches to a new scene, then prints the same information for the new scene. To use the script, attach it to a GameObject and run the project.

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class SwitchSceneAndQueryInfo : MonoBehaviour
{
    public static void QuerySceneInfo(Scene scene)
    {
        Debug.Log("Scene name: " + scene.name);
        Debug.Log("Scene path: " + scene.path);
        Debug.Log("Scene build index: " + scene.buildIndex);
        Debug.Log("Scene is dirty: " + scene.isDirty);
        Debug.Log("Scene is loaded: " + scene.isLoaded);
        Debug.Log("Scene root count: " + scene.rootCount);
    }

    public void Start()
    {
        // Query information about the currently active scene
        Scene currentScene = SceneManager.GetActiveScene();
        QuerySceneInfo(currentScene);

        // Create a new scene and switch to it
        var newScene = SceneManager.CreateScene("MyNewScene");
        SceneManager.SetActiveScene(newScene);
        SceneManager.UnloadSceneAsync(currentScene);

        // Query information about the new scene
        QuerySceneInfo(newScene);
    }
}
```

Additional resources: [SceneAsset](SceneAsset.md).

### Properties

| Property | Description |
| --- | --- |
| [buildIndex](SceneManagement.Scene-buildIndex.md) | Return the index of the Scene in the Build Settings. |
| [handle](SceneManagement.Scene-handle.md) | A unique identifier for a loaded scene. |
| [isDirty](SceneManagement.Scene-isDirty.md) | Returns true if the Scene is modified. |
| [isLoaded](SceneManagement.Scene-isLoaded.md) | IsLoaded is set to true after loading has completed and objects have been enabled. |
| [isSubScene](SceneManagement.Scene-isSubScene.md) | Whether this scene is a subscene. |
| [name](SceneManagement.Scene-name.md) | Returns the name of the Scene that is currently active in the game or app. |
| [path](SceneManagement.Scene-path.md) | Returns the relative path of the Scene. For example: "Assets/MyScenes/MyScene.unity". |
| [rootCount](SceneManagement.Scene-rootCount.md) | The number of root transforms of this Scene. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetRootGameObjects](SceneManagement.Scene.GetRootGameObjects.md) | Returns all the root game objects in the Scene. |
| [IsValid](SceneManagement.Scene.IsValid.md) | Whether this is a valid Scene. A Scene may be invalid if, for example, you tried to open a Scene that does not exist. In this case, the Scene returned from EditorSceneManager.OpenScene would return False for IsValid. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](SceneManagement.Scene-operator_ne.md) | Returns true if the Scenes are different. |
| [operator ==](SceneManagement.Scene-operator_eq.md) | Returns true if the Scenes are equal. |
