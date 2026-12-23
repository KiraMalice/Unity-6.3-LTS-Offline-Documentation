---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ProjectWindowCallback.EndNameEditAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ProjectWindowCallback.EndNameEditAction.html"
source_sha256: 8723bab8b388da020ce26be38ba8304caa6a690ea41abdc1f966197ede91a654
---

# EndNameEditAction

class in
UnityEditor.ProjectWindowCallback

/

Inherits from:[ScriptableObject](ScriptableObject.md)

## Declaration

```csharp

```

### Description

Base class to implement callbacks to be used when creating assets via the project window. You can extend the EndNameEditAction and write your own callback.

### Public Methods

| Method | Description |
| --- | --- |
| [Action](ProjectWindowCallback.EndNameEditAction.Action.md) | Unity calls this function when the user accepts an edited name, either by pressing the Enter key or by losing the keyboard input focus. |
| [Cancelled](ProjectWindowCallback.EndNameEditAction.Cancelled.md) | Unity calls this function when the user presses the Escape key to cancel editing a name. |
| [CleanUp](ProjectWindowCallback.EndNameEditAction.CleanUp.md) | Unity calls this function when the asset has been created allowing user to clean any allocated resources. |
| [OnEnable](ProjectWindowCallback.EndNameEditAction.OnEnable.md) | Unity calls this function when an asset is about to be created, allowing user to setup any actions that needs to be called during the asset creation process from the Project Browser. |

### Inherited Members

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
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
