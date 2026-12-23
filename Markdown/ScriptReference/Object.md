---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.html"
source_sha256: bec46c9369fc9b15818ce640e588f209dca9b51f01f87c69d41605b1b89c559f
---

# Object

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp

```

### Description

Base class for all objects Unity can reference.

`UnityEngine.Object` is the base class for all built-in Unity objects. Don't derive from or instantiate this class directly. Instead, use the appropriate subclass such as [GameObject](GameObject.md), [MonoBehaviour](MonoBehaviour.md), or [ScriptableObject](ScriptableObject.md).  
  
Any public variable you make that derives from `UnityEngine.Object` is shown in the Inspector as a drop target, allowing you to set the value from the GUI.  
  
Some APIs are designed to work with any Unity Object, so Object appears as a type in their signatures. For example, [Resources.LoadAll](Resources.LoadAll.md), [EditorJsonUtility.ToJson](EditorJsonUtility.ToJson.md) and [SerializedObject](SerializedObject.md).  
  
Each instance of a class that derives from `UnityEngine.Object` is linked to a counterpart native object. If the native counterpart is destroyed before the managed object is garbage collected, or if the instance references a missing asset or missing type, the managed instance can be in a detached state.  
  
Detached objects retain their InstanceID, but the object can't be used to call methods or access properties. Comparing objects in this state with `null` evaluates `true`, because of Unity's custom implementation of the equality (`==`) and inequality (`!=`) operators and [Object.bool](Object-operator_Object.md). However, because the managed object is not truly null, a call to `Object.ReferenceEquals(myobject, null)` returns `false`.  
  
The [null-conditional operator](https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/language-specification/expressions#null-conditional-operator)  (`?.`)
and the [null-coalescing operator](https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/language-specification/expressions#the-null-coalescing-operator) (`??`) are not supported with Unity Objects because
they can't be overridden to treat detached objects the same as null. It's only safe to use those operators if the checked objects are guaranteed to never be in a detached state.  
  
Additional resources: [Object in the Unity manual](../Manual/class-Object.md).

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

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
