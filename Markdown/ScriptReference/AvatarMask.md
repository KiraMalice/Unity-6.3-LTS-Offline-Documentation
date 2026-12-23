---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AvatarMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AvatarMask.html"
source_sha256: 0d65d8cd50b6e43749d04b03c7113b7e9cb26c79044f21626fbca697c672b6d7
---

# AvatarMask

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

[Switch to Manual](../Manual/class-AvatarMask.md "Go to AvatarMask Component in the Manual")

## Declaration

```csharp

```

### Description

AvatarMask is used to mask out humanoid body parts and transforms.

They can be used when importing animation or in an animator controller layer.

### Properties

| Property | Description |
| --- | --- |
| [transformCount](AvatarMask-transformCount.md) | Number of transforms. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AvatarMask](AvatarMask-ctor.md) | Creates a new AvatarMask. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddTransformPath](AvatarMask.AddTransformPath.md) | Adds a transform path into the AvatarMask. |
| [GetHumanoidBodyPartActive](AvatarMask.GetHumanoidBodyPartActive.md) | Returns true if the humanoid body part at the given index is active. |
| [GetTransformActive](AvatarMask.GetTransformActive.md) | Returns true if the transform at the given index is active. |
| [GetTransformPath](AvatarMask.GetTransformPath.md) | Returns the path of the transform at the given index. |
| [RemoveTransformPath](AvatarMask.RemoveTransformPath.md) | Removes a transform path from the AvatarMask. |
| [SetHumanoidBodyPartActive](AvatarMask.SetHumanoidBodyPartActive.md) | Sets the humanoid body part at the given index to active or not. |
| [SetTransformActive](AvatarMask.SetTransformActive.md) | Sets the tranform at the given index to active or not. |
| [SetTransformPath](AvatarMask.SetTransformPath.md) | Sets the path of the transform at the given index. |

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

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
