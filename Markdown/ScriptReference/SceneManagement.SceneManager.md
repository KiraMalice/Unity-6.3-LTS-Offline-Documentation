---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneManager.html"
source_sha256: 75ce61f78ce75045093217fd6be2954af7ebd135c6e25e86be34ca4dd5cfdf0f
---

# SceneManager

class in
UnityEngine.SceneManagement

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Manage scenes in the Player and in Play mode in the Editor.

You can use the SceneManager to manage and manipulate scenes in the Player.  
  
**Scene creation, loading and unloading**

- To create scenes dynamically at runtime, use [SceneManager.CreateScene](SceneManagement.SceneManager.CreateScene.md).
- To load scenes from built content, use [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) or [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md).
- Scenes cannot be saved at runtime.
- You can load multiple scenes simultaneously. To add more scenes to the currently open ones, use the [LoadSceneMode.Additive](SceneManagement.LoadSceneMode.Additive.md) option when calling [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) or [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md).
- You can load the same scene multiple times in both the Player and in Play mode in the Editor. In Edit mode in the Editor, SceneManager cannot be used and a scene can only be loaded once (using [EditorSceneManager](SceneManagement.EditorSceneManager.md)).
- To unload a scene explicitly, use [SceneManager.UnloadSceneAsync](SceneManagement.SceneManager.UnloadSceneAsync.md). All open scenes can be unloaded implicitly by loading another scene with [LoadSceneMode.Single](SceneManagement.LoadSceneMode.Single.md).

**Accessing loaded scenes**
  
  
The Scene Manager offers APIs to access currently loaded Scenes. For example, [SceneManager.loadedSceneCount](SceneManagement.SceneManager-loadedSceneCount.md), [SceneManager.GetSceneAt](SceneManagement.SceneManager.GetSceneAt.md), and [SceneManager.GetSceneByPath](SceneManagement.SceneManager.GetSceneByPath.md).  
  
**Scene manipulation**  
  
To move objects between scenes, use methods like [SceneManager.MergeScenes](SceneManagement.SceneManager.MergeScenes.md) and [SceneManager.MoveGameObjectToScene](SceneManagement.SceneManager.MoveGameObjectToScene.md).  
  
**SceneManager events**  
  
The SceneManager also exposes the following events:

- [SceneManager.activeSceneChanged](SceneManagement.SceneManager-activeSceneChanged.md)
- [SceneManager.sceneLoaded](SceneManagement.SceneManager-sceneLoaded.md)
- [SceneManager.sceneUnloaded](SceneManagement.SceneManager-sceneUnloaded.md)

Scripts can register on these events and then be notified when there are changes in the state of the SceneManager.  
  
**The scene list**  
  
The Player contains a BuildSettings object which records the list of scenes that are available to load. The contents of this list is exposed by [SceneManager.sceneCountInBuildSettings](SceneManagement.SceneManager-sceneCountInBuildSettings.md) and [SceneUtility.GetScenePathByBuildIndex](SceneManagement.SceneUtility.GetScenePathByBuildIndex.md).  
  
The contents of this list is determined when the Player is built:

- By default, all the enabled scenes in the [EditorBuildSettings.scenes](EditorBuildSettings-scenes.md) array are included. You can view and edit this list from the active profile in the Build Profiles window.
- When building via scripts with [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md), specify scenes using [BuildPlayerOptions.scenes](BuildPlayerOptions-scenes.md).

The scene order is crucial for several reasons:

- The first enabled scene in the Scene list (with a build index of 0) loads automatically when the Player starts.
- Earlier listed Scenes load faster due to optimized assignment of their dependent content to fewer sharedAsset files.
- [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) and [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md) supports loading scenes by index, determined by the order in [EditorBuildSettings.scenes](EditorBuildSettings-scenes.md) or [BuildPlayerOptions.scenes](BuildPlayerOptions-scenes.md) after any disabled scenes are removed.

**AssetBundles and Scenes**

- Additional scenes can be included in AssetBundles. When an [AssetBundle](AssetBundle.md) that contains scenes is loaded, its scenes become available to the SceneManager and can be loaded by path using [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) or [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md).
- Scenes from AssetBundles have a [Scene.buildIndex](SceneManagement.Scene-buildIndex.md) of -1.
- When loading scenes by path, a match from loaded AssetBundle takes priority over scenes in the Player build.

**Scene management in the Editor**

- Use [EditorSceneManager](SceneManagement.EditorSceneManager.md) instead of SceneManager for scene authoring and manipulation in the Editor.
- The [SceneManager](SceneManagement.SceneManager.md) API should only be used in Play mode. In Edit mode calls to unsupported methods such as [SceneManager.LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) will throw an invalid operation exception.
- In Play mode, only scenes listed in [EditorBuildSettings](EditorBuildSettings.md) are available to load, along with scenes from loaded AssetBundles, simulating Player behavior.

**Notes**

- Loading Scenes by index can be fragile due to potential reordering; the recommended best practice is to load scenes by path for better clarity.
- Loading scenes by filename (without a full path) can cause issues if multiple scenes share the same name; full path specification removes that ambiguity.

Additional resources: [EditorSceneManager](SceneManagement.EditorSceneManager.md), [SceneUtility](SceneManagement.SceneUtility.md), [Scene.buildIndex](SceneManagement.Scene-buildIndex.md), [EditorBuildSettingsScene.enabled](EditorBuildSettingsScene-enabled.md), [AssetBundle.GetAllScenePaths](AssetBundle.GetAllScenePaths.md).

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

// This MonoBehaviour could be placed as a component inside the first scene in the Build Profiles Scene List.
// When the Player starts it instantiates this MonoBehaviour, which in turn loads
// an additional scene.
public class SceneLoader : MonoBehaviour
{
    // This scene must be listed in the Scene List in the Build Profiles Window,
    // or available from a loaded AssetBundle.
    const string sceneToLoad = "Assets/Example/AnotherScene.unity";

    void Start()
    {
        var op = SceneManager.LoadSceneAsync(sceneToLoad, LoadSceneMode.Additive);
        op.completed += (AsyncOperation obj) =>
        {
            Scene loadedScene = SceneManager.GetSceneByPath(sceneToLoad);
            Debug.Log($"{sceneToLoad} finished loading (build index: {loadedScene.buildIndex}).");
            Debug.Log($"It has {loadedScene.rootCount} root(s).");
            Debug.Log($"There are now {SceneManager.loadedSceneCount} Scenes open.");
        };
    }

    private void OnDestroy()
    {
        // When closing the Scene containing this MonoBehaviour we also remove the Scene we loaded
        SceneManager.UnloadSceneAsync(sceneToLoad);
    }
}
```

```csharp
using System.Text;
using UnityEngine;
using UnityEngine.SceneManagement;

public class SceneInfo : MonoBehaviour
{
    void Start()
    {
        LogSceneManagerState();
    }

    void LogSceneManagerState()
    {
        var sb = new StringBuilder();
        sb.AppendLine("SceneManager state");

        sb.AppendLine($"Active Scene: {SceneManager.GetActiveScene().path}");

        sb.AppendLine($"Scene List (size {SceneManager.sceneCountInBuildSettings})");
        for(int i = 0; i < SceneManager.sceneCountInBuildSettings; i++)
        {
            var scenePath = SceneUtility.GetScenePathByBuildIndex(i);
            sb.AppendLine($"  {i}: {scenePath}");
        }

        sb.AppendLine($"Loaded Scenes (size {SceneManager.sceneCount})");
        for(int i = 0; i < SceneManager.sceneCount; i++)
        {
            var scene = SceneManager.GetSceneAt(i);
            sb.AppendLine($"  {i}: {scene.path}");
        }

        Debug.Log(sb.ToString());
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [loadedSceneCount](SceneManagement.SceneManager-loadedSceneCount.md) | The number of loaded Scenes. |
| [sceneCount](SceneManagement.SceneManager-sceneCount.md) | The current number of Scenes. |
| [sceneCountInBuildSettings](SceneManagement.SceneManager-sceneCountInBuildSettings.md) | Number of Scenes in Build Settings. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateScene](SceneManagement.SceneManager.CreateScene.md) | Create an empty new Scene at runtime with the given name. |
| [GetActiveScene](SceneManagement.SceneManager.GetActiveScene.md) | Gets the currently active Scene. |
| [GetSceneAt](SceneManagement.SceneManager.GetSceneAt.md) | Gets the scene at the specified index in the SceneManager's scene list. This includes scenes that are currently loading or unloading. |
| [GetSceneByBuildIndex](SceneManagement.SceneManager.GetSceneByBuildIndex.md) | Get a Scene struct from a build index. |
| [GetSceneByName](SceneManagement.SceneManager.GetSceneByName.md) | Searches through the Scenes loaded for a Scene with the given name. |
| [GetSceneByPath](SceneManagement.SceneManager.GetSceneByPath.md) | Searches all Scenes loaded for a Scene that has the given asset path. |
| [LoadScene](SceneManagement.SceneManager.LoadScene.md) | Loads the Scene by its name or index in Build Settings. |
| [LoadSceneAsync](SceneManagement.SceneManager.LoadSceneAsync.md) | Loads the Scene asynchronously in the background. |
| [MergeScenes](SceneManagement.SceneManager.MergeScenes.md) | This will merge the source Scene into the destinationScene. |
| [MoveGameObjectsToScene](SceneManagement.SceneManager.MoveGameObjectsToScene.md) | Move multiple GameObjects, represented by a NativeArray of instance IDs, from their current Scene to a new Scene. |
| [MoveGameObjectToScene](SceneManagement.SceneManager.MoveGameObjectToScene.md) | Move a GameObject from its current Scene to a new Scene. |
| [SetActiveScene](SceneManagement.SceneManager.SetActiveScene.md) | Set the Scene to be active. |
| [UnloadSceneAsync](SceneManagement.SceneManager.UnloadSceneAsync.md) | Destroys all GameObjects associated with the given Scene and removes the Scene from the SceneManager. |

### Events

| Event | Description |
| --- | --- |
| [activeSceneChanged](SceneManagement.SceneManager-activeSceneChanged.md) | Subscribe to this event to get notified when the active Scene has changed. |
| [sceneLoaded](SceneManagement.SceneManager-sceneLoaded.md) | Assign a custom callback to this event to get notifications when a Scene has loaded. |
| [sceneUnloaded](SceneManagement.SceneManager-sceneUnloaded.md) | Add a delegate to this to get notifications when a Scene has unloaded. |
