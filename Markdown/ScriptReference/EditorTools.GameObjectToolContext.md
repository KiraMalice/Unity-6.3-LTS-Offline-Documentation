---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.GameObjectToolContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.GameObjectToolContext.html"
source_sha256: c02b0017d9686acecc8ea1037c7ff12c77c0140c13a58d1163203937f4386e18
---

# GameObjectToolContext

class in
UnityEditor.EditorTools

/

Inherits from:[EditorTools.EditorToolContext](EditorTools.EditorToolContext.md)

## Declaration

```csharp

```

### Description

This class represents the default context for manipulation tools. When [GameObjectToolContext](EditorTools.GameObjectToolContext.md) is active, manipulation tools affect the transform property of GameObjects in the [SceneView](SceneView.md) [Selection](Selection.md).

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [overridesDefaultSelection](EditorTools.EditorToolContext-overridesDefaultSelection.md) | Defines if the context is overriding the scene selection. |
| [target](EditorTools.EditorToolContext-target.md) | The object being inspected. |
| [targets](EditorTools.EditorToolContext-targets.md) | An array of the objects being inspected. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetAdditionalToolTypes](EditorTools.EditorToolContext.GetAdditionalToolTypes.md) | Get an additional collection of tools to display in the same category as the built-in transform tools. |
| [OnActivated](EditorTools.EditorToolContext.OnActivated.md) | Invoked after this EditorToolContext becomes the active tool context. |
| [OnToolGUI](EditorTools.EditorToolContext.OnToolGUI.md) | Implements any common functionality for the set of manipulation tools available for this context. |
| [OnWillBeDeactivated](EditorTools.EditorToolContext.OnWillBeDeactivated.md) | Invoked before this EditorToolContext stops being the active tool context. |
| [PopulateMenu](EditorTools.EditorToolContext.PopulateMenu.md) | Adds menu items to the Scene view context menu. |
| [ResolveTool](EditorTools.EditorToolContext.ResolveTool.md) | Returns the matching EditorTool type for the specified Tool given the context. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetEditorToolType](EditorTools.EditorToolContext.GetEditorToolType.md) | Defines the EditorTool type for a given Tool. |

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
