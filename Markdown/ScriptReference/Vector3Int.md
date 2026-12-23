---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int.html"
source_sha256: ff4a4b35507d7e10b34add2ff40ae91149d044d1990a83c8e0e6a2e972740316
---

# Vector3Int

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Representation of 3D vectors and points using integers.

This structure is used in some places to represent 3D positions and vectors that don't require the precision of floating-point.

### Static Properties

| Property | Description |
| --- | --- |
| [back](Vector3Int-back.md) | The unit vector in the negative z direction |
| [down](Vector3Int-down.md) | Shorthand for writing Vector3Int(0, -1, 0). |
| [forward](Vector3Int-forward.md) | Shorthand for writing Vector3Int(0, 0, 1). |
| [left](Vector3Int-left.md) | Shorthand for writing Vector3Int(-1, 0, 0). |
| [one](Vector3Int-one.md) | Shorthand for writing Vector3Int(1, 1, 1). |
| [right](Vector3Int-right.md) | Shorthand for writing Vector3Int(1, 0, 0). |
| [up](Vector3Int-up.md) | Shorthand for writing Vector3Int(0, 1, 0). |
| [zero](Vector3Int-zero.md) | Shorthand for writing Vector3Int(0, 0, 0). |

### Properties

| Property | Description |
| --- | --- |
| [magnitude](Vector3Int-magnitude.md) | Returns the length of this vector (Read Only). |
| [sqrMagnitude](Vector3Int-sqrMagnitude.md) | Returns the squared length of this vector (Read Only). |
| [this[int]](Vector3Int.Index_operator.md) | Access the x, y or z component using [0], [1] or [2] respectively. |
| [x](Vector3Int-x.md) | X component of the vector. |
| [y](Vector3Int-y.md) | Y component of the vector. |
| [z](Vector3Int-z.md) | Z component of the vector. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Vector3Int](Vector3Int-ctor.md) | Initializes and returns an instance of a new Vector3Int with x, y, z components. |

### Public Methods

| Method | Description |
| --- | --- |
| [Clamp](Vector3Int.Clamp.md) | Clamps the Vector3Int to the bounds given by min and max. |
| [Equals](Vector3Int.Equals.md) | Determines if an object is equal to this vector. |
| [GetHashCode](Vector3Int.GetHashCode.md) | Gets the hash code for the Vector3Int. |
| [Set](Vector3Int.Set.md) | Set x, y and z components of an existing Vector3Int. |
| [ToString](Vector3Int.ToString.md) | Formats this vector as a string. |

### Static Methods

| Method | Description |
| --- | --- |
| [CeilToInt](Vector3Int.CeilToInt.md) | Converts a Vector3 to a Vector3Int by doing a Ceiling to each value. |
| [Distance](Vector3Int.Distance.md) | Calculates the distance between two given vectors. |
| [FloorToInt](Vector3Int.FloorToInt.md) | Converts a given Vector3 into a Vector3Int by doing a Floor to each value. |
| [Max](Vector3Int.Max.md) | Creates a vector that is made from the largest components of two vectors. |
| [Min](Vector3Int.Min.md) | Creates a vector that is made from the smallest components of two vectors. |
| [RoundToInt](Vector3Int.RoundToInt.md) | Converts a Vector3 to a Vector3Int by doing a Round to each value. |
| [Scale](Vector3Int.Scale.md) | Multiplies two vectors component-wise. |

### Operators

| Operator | Description |
| --- | --- |
| [operator -](Vector3Int-operator_subtract.md) | Subtracts one vector from another. |
| [operator !=](Vector3Int-operator_ne.md) | Returns true if the vectors are different. |
| [operator \*](Vector3Int-operator_multiply.md) | Multiplies a vector by another vector. |
| [operator /](Vector3Int-operator_divide.md) | Divides a vector by a number. |
| [operator +](Vector3Int-operator_add.md) | Adds two vectors. |
| [operator ==](Vector3Int-operator_eq.md) | Returns true if the vectors are equal. |
| [Vector2Int](Vector3Int-operator_Vector2Int.md) | Converts a Vector3Int into a Vector2Int. |
| [Vector3](Vector3Int-operator_Vector3Int.md) | Converts a Vector3Int to a Vector3. |
