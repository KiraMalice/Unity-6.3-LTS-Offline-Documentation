---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterial.html"
source_sha256: be21c6d5d08e26193888e5d0f6d51cb42a5e871ceb32bb8dee1d4135a2796408
---

# PhysicsMaterial

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

[Switch to Manual](../Manual/class-PhysicsMaterial.md "Go to PhysicsMaterial Component in the Manual")

## Declaration

```csharp

```

### Description

Physics material describes how to handle colliding objects (friction, bounciness).

Additional resources: [Collider](Collider.md).

### Properties

| Property | Description |
| --- | --- |
| [bounceCombine](PhysicsMaterial-bounceCombine.md) | Determines how the bounciness is combined. |
| [bounciness](PhysicsMaterial-bounciness.md) | How bouncy is the surface? A value of 0 will not bounce. A value of 1 will bounce without any loss of energy. |
| [dynamicFriction](PhysicsMaterial-dynamicFriction.md) | The friction used when already moving. This value is usually between 0 and 1. |
| [frictionCombine](PhysicsMaterial-frictionCombine.md) | Determines how the friction is combined. |
| [staticFriction](PhysicsMaterial-staticFriction.md) | The friction coefficient used when an object is lying on a surface. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsMaterial](PhysicsMaterial-ctor.md) | Creates a new material. |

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
