---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterial2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterial2D.html"
source_sha256: f25324a49960013dc3d54697e2b2299f77f0fc7e6656d3204cc03aa5f1f422b9
---

# PhysicsMaterial2D

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Asset type that defines the surface properties of a [Collider2D](Collider2D.md).

When two Colllider2D come into contact, the physics system uses both friction and bounciness if it needs to calculate a collision response.

### Properties

| Property | Description |
| --- | --- |
| [bounceCombine](PhysicsMaterial2D-bounceCombine.md) | Determines how the effective bounciness is calculated when two Collider2D come into contact. |
| [bounciness](PhysicsMaterial2D-bounciness.md) | Coefficient of restitution. |
| [friction](PhysicsMaterial2D-friction.md) | Coefficient of friction. |
| [frictionCombine](PhysicsMaterial2D-frictionCombine.md) | Determines how the effective friction is calculated when two Collider2D come into contact. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetCombinedValues](PhysicsMaterial2D.GetCombinedValues.md) | Calculates the effective value used when two Collider2D come into contact with their own PhysicsMaterial2D. |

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
