---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tools.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tools.html"
source_sha256: 591cea204455f1a3c982fdb14c08a9db16501ea9b39baacfa01e2393996d78b5
---

# Tools

class in
UnityEditor

/

Inherits from:[ScriptableObject](ScriptableObject.md)

## Declaration

```csharp

```

### Description

Class used to manipulate the tools used in Unity's Scene View.

### Static Properties

| Property | Description |
| --- | --- |
| [current](Tools-current.md) | The tool that is currently selected for the Scene View. |
| [handlePosition](Tools-handlePosition.md) | The position of the tool handle in world space. |
| [handleRect](Tools-handleRect.md) | The rectangle used for the rect tool. |
| [handleRectRotation](Tools-handleRectRotation.md) | The rotation of the rect tool handle in world space. |
| [handleRotation](Tools-handleRotation.md) | The rotation of the tool handle in world space. |
| [hidden](Tools-hidden.md) | Hides the Tools(Move, Rotate, Resize) handles in the Scene view. |
| [pivotMode](Tools-pivotMode.md) | Are we in Center or Pivot mode. |
| [pivotRotation](Tools-pivotRotation.md) | What's the rotation of the tool handle. |
| [rectBlueprintMode](Tools-rectBlueprintMode.md) | Is the rect handle in blueprint mode? |
| [viewTool](Tools-viewTool.md) | The option that is currently active for the View tool in the Scene view. |
| [viewToolActive](Tools-viewToolActive.md) | Returns true if the active tool is a view or navigation tool. |
| [visibleLayers](Tools-visibleLayers.md) | Which layers are visible in the Scene view. |

### Events

| Event | Description |
| --- | --- |
| [pivotModeChanged](Tools-pivotModeChanged.md) | Callback triggered when the pivot mode changes. |
| [pivotRotationChanged](Tools-pivotRotationChanged.md) | Callback triggered when the pivot rotation changes. |
| [viewToolChanged](Tools-viewToolChanged.md) | Callback triggered when the view tool changes. |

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
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
