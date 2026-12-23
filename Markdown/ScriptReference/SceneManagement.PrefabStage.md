---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PrefabStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PrefabStage.html"
source_sha256: 9b6e4add98a3aa1f1c364c27e2ab25422fd8b8644efca4c51b5b3d57d5d72404
---

# PrefabStage

class in
UnityEditor.SceneManagement

/

Inherits from:[SceneManagement.PreviewSceneStage](SceneManagement.PreviewSceneStage.md)

## Declaration

```csharp

```

### Description

The PrefabStage class represents an editing context for Prefab Assets.

A stage is an editing context which includes a collection of Scenes. The main stage contains all the currently open regular Scenes, while a Prefab stage contains a preview Scene used solely for editing the Prefab in.  
  
The breadcrumbs which are shown in the Scene view when in Prefab Mode each represent a stage. Those with a Prefab icon represent Prefab stages.

### Properties

| Property | Description |
| --- | --- |
| [assetPath](SceneManagement.PrefabStage-assetPath.md) | The asset path where the Prefab Asset file is stored, relative to the project root. |
| [mode](SceneManagement.PrefabStage-mode.md) | The Prefab Stage can be opened either in isolation or in context. |
| [openedFromInstanceObject](SceneManagement.PrefabStage-openedFromInstanceObject.md) | A GameObject inside the Prefab instance that you opened Prefab Mode through. |
| [openedFromInstanceRoot](SceneManagement.PrefabStage-openedFromInstanceRoot.md) | The root of the Prefab instance that you opened Prefab Mode through. |
| [prefabContentsRoot](SceneManagement.PrefabStage-prefabContentsRoot.md) | The root GameObject of the loaded Prefab Asset contents. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearDirtiness](SceneManagement.PrefabStage.ClearDirtiness.md) | Clear the dirtyness flag for the Prefab stage. |
| [IsPartOfPrefabContents](SceneManagement.PrefabStage.IsPartOfPrefabContents.md) | Returns true if the given GameObject is part of the loaded Prefab Asset contents in the Prefab stage. |

### Events

| Event | Description |
| --- | --- |
| [prefabSaved](SceneManagement.PrefabStage-prefabSaved.md) | Callback that is invoked whenever the contents of a Prefab stage has been saved. |
| [prefabSaving](SceneManagement.PrefabStage-prefabSaving.md) | Callback that's invoked whenever the contents of a Prefab stage is about to be saved. |
| [prefabStageClosing](SceneManagement.PrefabStage-prefabStageClosing.md) | Callback that's invoked whenever a Prefab stage is about to be opened. |
| [prefabStageDirtied](SceneManagement.PrefabStage-prefabStageDirtied.md) | Callback that's invoked whenever a Prefab stage changes from unmodified to modified. |
| [prefabStageOpened](SceneManagement.PrefabStage-prefabStageOpened.md) | Callback that's invoked whenever a Prefab stage has been opened. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |
| [scene](SceneManagement.PreviewSceneStage-scene.md) | The preview Scene this stage controls. Stage content should be moved into this Scene. |
| [stageHandle](SceneManagement.PreviewSceneStage-stageHandle.md) | See Stage.stageHandle. |
| [assetPath](SceneManagement.Stage-assetPath.md) | The path of the Asset file associated with the stage, relative to the project root folder. |
| [stageHandle](SceneManagement.Stage-stageHandle.md) | The StageHandle struct for this stage. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |
| [FindComponentOfType](SceneManagement.Stage.FindComponentOfType.md) | Returns the first active loaded object of the given type. |
| [FindComponentsOfType](SceneManagement.Stage.FindComponentsOfType.md) | Returns a list of all active loaded objects of the given type. |
| [GetCombinedSceneCullingMaskForCamera](SceneManagement.Stage.GetCombinedSceneCullingMaskForCamera.md) | Gets the Scene culling mask from this Stage. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnCloseStage](SceneManagement.PreviewSceneStage.OnCloseStage.md) | Unity calls this method when the Stage is closed. Classes that inherit from PreviewSceneStage should implement cleanup logic in this method. |
| [OnOpenStage](SceneManagement.PreviewSceneStage.OnOpenStage.md) | Unity calls this method when the Stage is opened. Classes that inherit from PreviewSceneStage should implement initialization logic in this method. |
| [CreateHeaderContent](SceneManagement.Stage.CreateHeaderContent.md) | Creates the header content for this Stage. Both the Hierarchy window header and Scene view breadcrumb bar use this content. |
| [GetHashForStateStorage](SceneManagement.Stage.GetHashForStateStorage.md) | Unity calls this method to get a hash code that is used to save the state of the Stage to disk. |
| [OnCloseStage](SceneManagement.Stage.OnCloseStage.md) | Unity calls this method when the Stage is closed. Classes that inherit from Stage should implement cleanup logic in this method. |
| [OnDisable](SceneManagement.Stage.OnDisable.md) | See ScriptableObject.OnDisable. |
| [OnEnable](SceneManagement.Stage.OnEnable.md) | See ScriptableObject.OnEnable. |
| [OnFirstTimeOpenStageInSceneView](SceneManagement.Stage.OnFirstTimeOpenStageInSceneView.md) | Unity calls this method the first time a Stage is opened for a specific Asset, for a specific Scene view. |
| [OnOpenStage](SceneManagement.Stage.OnOpenStage.md) | Unity calls this method when the Stage is opened. Classes that inherit from Stage should implement initialization logic in this method. |
| [OnReturnToStage](SceneManagement.Stage.OnReturnToStage.md) | Unity calls this method when you return to a Stage that is already open. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
