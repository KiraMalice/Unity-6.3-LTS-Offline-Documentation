---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.html"
source_sha256: fa7d78e93ba7c20ad13f25564f727a9d894455db5b4519d4edede2b8592d2430
---

# SceneVisibilityManager

class in
UnityEditor

/

Inherits from:[ScriptableSingleton\_1](ScriptableSingleton_1.md)

## Declaration

```csharp

```

### Description

Manages Scene Visibility in the editor.

### Public Methods

| Method | Description |
| --- | --- |
| [AreAllDescendantsHidden](SceneVisibilityManager.AreAllDescendantsHidden.md) | Checks whether all the descendants of a GameObject are hidden. |
| [AreAllDescendantsVisible](SceneVisibilityManager.AreAllDescendantsVisible.md) | Checks whether all the descendants are visible. |
| [AreAnyDescendantsHidden](SceneVisibilityManager.AreAnyDescendantsHidden.md) | Checks whether any descendants are hidden. |
| [DisableAllPicking](SceneVisibilityManager.DisableAllPicking.md) | Disables picking on all GameObjects. |
| [DisablePicking](SceneVisibilityManager.DisablePicking.md) | Disables picking on a GameObject, or an Array of GameObjects, and their descendants. |
| [EnableAllPicking](SceneVisibilityManager.EnableAllPicking.md) | Enables picking on all GameObjects. |
| [EnablePicking](SceneVisibilityManager.EnablePicking.md) | Enables picking on a GameObject, or an array of GameObjects, and its descendants. |
| [ExitIsolation](SceneVisibilityManager.ExitIsolation.md) | Exits Isolation Mode. |
| [Hide](SceneVisibilityManager.Hide.md) | Hides a GameObject, or an Array of GameObjects, and their descendants. |
| [HideAll](SceneVisibilityManager.HideAll.md) | Hides all GameObjects. |
| [IsCurrentStageIsolated](SceneVisibilityManager.IsCurrentStageIsolated.md) | Checks whether the current stage is in Isolation mode. |
| [IsHidden](SceneVisibilityManager.IsHidden.md) | Checks the hidden state of a GameObject and, optionally, its descendants. |
| [Isolate](SceneVisibilityManager.Isolate.md) | Isolates a GameObject and its descendants. |
| [IsPickingDisabled](SceneVisibilityManager.IsPickingDisabled.md) | Checks the picking state of a GameObject and, optionally, its descendants. |
| [IsPickingDisabledOnAllDescendants](SceneVisibilityManager.IsPickingDisabledOnAllDescendants.md) | Checks whether all the descendants of a GameObject have picking disabled. |
| [IsPickingDisabledOnAnyDescendant](SceneVisibilityManager.IsPickingDisabledOnAnyDescendant.md) | Checks whether any descendants have picking disabled. |
| [IsPickingEnabledOnAllDescendants](SceneVisibilityManager.IsPickingEnabledOnAllDescendants.md) | Checks whether all the descendants are pickable. |
| [Show](SceneVisibilityManager.Show.md) | Shows a GameObject, or an array of GameObjects, and its descendants. |
| [ShowAll](SceneVisibilityManager.ShowAll.md) | Shows all GameObjects. |
| [TogglePicking](SceneVisibilityManager.TogglePicking.md) | Toggles the picking ability of a GameObject. |
| [ToggleVisibility](SceneVisibilityManager.ToggleVisibility.md) | Toggles the visible state of a GameObject. |

### Events

| Event | Description |
| --- | --- |
| [pickingChanged](SceneVisibilityManager-pickingChanged.md) | The event raised whenever the picking state of a GameObject changes. |
| [visibilityChanged](SceneVisibilityManager-visibilityChanged.md) | The event raised whenever the visibility of a GameObject changes. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [instance](ScriptableSingleton_1-instance.md) | Gets the instance of the Singleton. Unity creates the Singleton instance when this property is accessed for the first time. If you use the FilePathAttribute, then Unity loads the data on the first access as well. |

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Protected Methods

| Method | Description |
| --- | --- |
| [Save](ScriptableSingleton_1.Save.md) | Saves the current state of the ScriptableSingleton. |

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
| [GetFilePath](ScriptableSingleton_1.GetFilePath.md) | Get the file path where this ScriptableSingleton is saved to. |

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
