---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2Int.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2Int.html"
source_sha256: 416c38d636fb1ea891e997e060129baf8ddfa2ac103ba4b0d9eca8ca4511e9c7
---

# Vector2Int

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Representation of 2D vectors and points using integers.

This structure is used in some places to represent 2D positions and vectors that don't require the precision of floating-point.

### Static Properties

| Property | Description |
| --- | --- |
| [down](Vector2Int-down.md) | Shorthand for writing Vector2Int(0, -1). |
| [left](Vector2Int-left.md) | Shorthand for writing Vector2Int(-1, 0). |
| [one](Vector2Int-one.md) | Shorthand for writing Vector2Int(1, 1). |
| [right](Vector2Int-right.md) | Shorthand for writing Vector2Int(1, 0). |
| [up](Vector2Int-up.md) | Shorthand for writing Vector2Int(0, 1). |
| [zero](Vector2Int-zero.md) | Shorthand for writing Vector2Int(0, 0). |

### Properties

| Property | Description |
| --- | --- |
| [magnitude](Vector2Int-magnitude.md) | Returns the length of this vector (Read Only). |
| [sqrMagnitude](Vector2Int-sqrMagnitude.md) | Returns the squared length of this vector (Read Only). |
| [this[int]](Vector2Int.Index_operator.md) | Access the x or y component using [0] or [1] respectively. |
| [x](Vector2Int-x.md) | X component of the vector. |
| [y](Vector2Int-y.md) | Y component of the vector. |

### Public Methods

| Method | Description |
| --- | --- |
| [Clamp](Vector2Int.Clamp.md) | Clamps the Vector2Int to the bounds given by min and max. |
| [Equals](Vector2Int.Equals.md) | Evaluates if a vector and obejct are equal to each other. |
| [GetHashCode](Vector2Int.GetHashCode.md) | Gets the hash code for the Vector2Int. |
| [Set](Vector2Int.Set.md) | Set x and y components of an existing Vector2Int. |
| [ToString](Vector2Int.ToString.md) | Formats this vector as a string. |

### Static Methods

| Method | Description |
| --- | --- |
| [CeilToInt](Vector2Int.CeilToInt.md) | Converts a Vector2 to a Vector2Int by doing a Ceiling to each value. |
| [Distance](Vector2Int.Distance.md) | Calculates the distance between two vectors. |
| [FloorToInt](Vector2Int.FloorToInt.md) | Converts a Vector2 to a Vector2Int by doing a Floor to each value. |
| [Max](Vector2Int.Max.md) | Creates a vector that is made from the largest components of two vectors. |
| [Min](Vector2Int.Min.md) | Creates a vector that is made from the smallest components of two vectors. |
| [RoundToInt](Vector2Int.RoundToInt.md) | Converts a Vector2 to a Vector2Int by doing a Round to each value. |
| [Scale](Vector2Int.Scale.md) | Multiplies two vectors component-wise. |

### Operators

| Operator | Description |
| --- | --- |
| [operator -](Vector2Int-operator_subtract.md) | Subtracts one vector from another. |
| [operator !=](Vector2Int-operator_ne.md) | Returns true if the vectors are different. |
| [operator \*](Vector2Int-operator_multiply.md) | Multiplies one vector by another. |
| [operator /](Vector2Int-operator_divide.md) | Divides a vector by a number. |
| [operator +](Vector2Int-operator_add.md) | Adds two vectors. |
| [operator ==](Vector2Int-operator_eq.md) | Returns true if the vectors are equal. |
| [Vector2](Vector2Int-operator_Vector2Int.md) | Converts a Vector2Int to a Vector2. |
| [Vector3Int](Vector2Int-operator_Vector3Int.md) | Converts a Vector2Int to a Vector3Int. |
