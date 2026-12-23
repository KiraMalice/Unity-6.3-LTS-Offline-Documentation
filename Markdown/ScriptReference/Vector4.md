---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.html"
source_sha256: bc3d9833c1ae36715e81a3e6f4f6d1dfe13a71649653e624da011d314edc768a
---

# Vector4

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Representation of four-dimensional vectors.

This structure is used in some places to represent four component vectors (e.g. mesh tangents,
parameters for shaders). In the majority of other cases a [Vector3](Vector3.md) is used.

### Static Properties

| Property | Description |
| --- | --- |
| [negativeInfinity](Vector4-negativeInfinity.md) | Shorthand for writing Vector4(float.NegativeInfinity, float.NegativeInfinity, float.NegativeInfinity, float.NegativeInfinity). |
| [one](Vector4-one.md) | Shorthand for writing Vector4(1,1,1,1). |
| [positiveInfinity](Vector4-positiveInfinity.md) | Shorthand for writing Vector4(float.PositiveInfinity, float.PositiveInfinity, float.PositiveInfinity, float.PositiveInfinity). |
| [zero](Vector4-zero.md) | Shorthand for writing Vector4(0,0,0,0). |

### Properties

| Property | Description |
| --- | --- |
| [magnitude](Vector4-magnitude.md) | Returns the length of this vector (Read Only). |
| [normalized](Vector4-normalized.md) | Creates a normalized copy of a vector based on the current vector. |
| [sqrMagnitude](Vector4-sqrMagnitude.md) | Returns the squared length of this vector (Read Only). |
| [this[int]](Vector4.Index_operator.md) | Access the x, y, z, w components using [0], [1], [2], [3] respectively. |
| [w](Vector4-w.md) | W component of the vector. |
| [x](Vector4-x.md) | X component of the vector. |
| [y](Vector4-y.md) | Y component of the vector. |
| [z](Vector4-z.md) | Z component of the vector. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Vector4](Vector4-ctor.md) | Creates a new vector with given x, y, z, w components. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Vector4.Equals.md) | Compares two vectors to each other and evaluates if they are equal. |
| [Set](Vector4.Set.md) | Set x, y, z and w components of an existing Vector4. |
| [ToString](Vector4.ToString.md) | Formats this vector as a string. |

### Static Methods

| Method | Description |
| --- | --- |
| [Distance](Vector4.Distance.md) | Returns the distance between a and b. |
| [Dot](Vector4.Dot.md) | Calculates the dot product of two vectors. |
| [Lerp](Vector4.Lerp.md) | Linearly interpolates between two vectors. |
| [LerpUnclamped](Vector4.LerpUnclamped.md) | Linearly interpolates between two vectors. |
| [Max](Vector4.Max.md) | Creates a vector that is made from the largest components of two vectors. |
| [Min](Vector4.Min.md) | Creates a vector that is made from the smallest components of two vectors. |
| [MoveTowards](Vector4.MoveTowards.md) | Moves a point current towards target. |
| [Normalize](Vector4.Normalize.md) | Makes this vector have a magnitude of 1. |
| [Project](Vector4.Project.md) | Projects a vector onto another vector. |
| [Scale](Vector4.Scale.md) | Multiplies two vectors component-wise. |

### Operators

| Operator | Description |
| --- | --- |
| [operator -](Vector4-operator_subtract.md) | Subtracts one vector from another. |
| [operator \*](Vector4-operator_multiply.md) | Multiplies a vector by a number. |
| [operator /](Vector4-operator_divide.md) | Divides a vector by a number. |
| [operator +](Vector4-operator_add.md) | Adds two vectors. |
| [operator ==](Vector4-operator_eq.md) | Returns true if two vectors are approximately equal. |
| [Vector2](Vector4-operator_Vector4.md) | Converts a Vector4 to a Vector2. |
| [Vector3](Vector4-operator_Vector4.md) | Converts a Vector4 to a Vector3. |
| [Vector4](Vector4-operator_Vector3.md) | Converts a Vector3 to a Vector4. |
| [Vector4](Vector4-operator_Vector2.md) | Converts a Vector2 to a Vector4. |
