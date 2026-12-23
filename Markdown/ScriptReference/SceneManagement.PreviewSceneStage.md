---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PreviewSceneStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PreviewSceneStage.html"
source_sha256: c655bb5dd893ff076d4ec5a3f862d7c8d0f287cda0f4fb47907a8971cb814ad6
---

# PreviewSceneStage

class in
UnityEditor.SceneManagement

/

Inherits from:[SceneManagement.Stage](SceneManagement.Stage.md)

## Declaration

```csharp

```

### Description

The PreviewSceneStage class represents an editing context based on a single preview Scene.

You can create a custom type of Stage by implementing a class that inherits from the abstract PreviewSceneStage class. Your custom Stage should ensure any content it controls is moved into the preview Scene that the stage controls.  
  
Your custom Stage class should implement [OnOpenStage](SceneManagement.PreviewSceneStage.OnOpenStage.md) and [OnCloseStage](SceneManagement.PreviewSceneStage.OnCloseStage.md). Unity calls those methods when your stage is opened and closed; you should not call them yourself. To open a Stage of your custom type, use [StageUtility.GoToStage](SceneManagement.StageUtility.GoToStage.md).

### Properties

| Property | Description |
| --- | --- |
| [scene](SceneManagement.PreviewSceneStage-scene.md) | The preview Scene this stage controls. Stage content should be moved into this Scene. |
| [stageHandle](SceneManagement.PreviewSceneStage-stageHandle.md) | See Stage.stageHandle. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnCloseStage](SceneManagement.PreviewSceneStage.OnCloseStage.md) | Unity calls this method when the Stage is closed. Classes that inherit from PreviewSceneStage should implement cleanup logic in this method. |
| [OnOpenStage](SceneManagement.PreviewSceneStage.OnOpenStage.md) | Unity calls this method when the Stage is opened. Classes that inherit from PreviewSceneStage should implement initialization logic in this method. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |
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
| [CreateHeaderContent](SceneManagement.Stage.CreateHeaderContent.md) | Creates the header content for this Stage. Both the Hierarchy window header and Scene view breadcrumb bar use this content. |
| [GetHashForStateStorage](SceneManagement.Stage.GetHashForStateStorage.md) | Unity calls this method to get a hash code that is used to save the state of the Stage to disk. |
| [OnDisable](SceneManagement.Stage.OnDisable.md) | See ScriptableObject.OnDisable. |
| [OnEnable](SceneManagement.Stage.OnEnable.md) | See ScriptableObject.OnEnable. |
| [OnFirstTimeOpenStageInSceneView](SceneManagement.Stage.OnFirstTimeOpenStageInSceneView.md) | Unity calls this method the first time a Stage is opened for a specific Asset, for a specific Scene view. |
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
