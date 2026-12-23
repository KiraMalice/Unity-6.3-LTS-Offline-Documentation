---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.html"
source_sha256: 4415e21feff184407650a17c7ba380547ca48c1142b07ff4c2c9349fc4204f5a
---

# Vector3

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Representation of 3D vectors and points.

This structure is used throughout Unity to pass 3D positions and directions around.
It also contains functions for doing common vector operations.  
  
Besides the functions listed below, other classes can be used to manipulate vectors and points as well.
For example the [Quaternion](Quaternion.md) and the [Matrix4x4](Matrix4x4.md) classes are useful for rotating or transforming vectors and points.

### Static Properties

| Property | Description |
| --- | --- |
| [back](Vector3-back.md) | Shorthand for writing Vector3(0, 0, -1). |
| [down](Vector3-down.md) | Shorthand for writing Vector3(0, -1, 0). |
| [forward](Vector3-forward.md) | Shorthand for writing Vector3(0, 0, 1). |
| [left](Vector3-left.md) | Shorthand for writing Vector3(-1, 0, 0). |
| [negativeInfinity](Vector3-negativeInfinity.md) | Shorthand for writing Vector3(float.NegativeInfinity, float.NegativeInfinity, float.NegativeInfinity). |
| [one](Vector3-one.md) | Shorthand for writing Vector3(1, 1, 1). |
| [positiveInfinity](Vector3-positiveInfinity.md) | Shorthand for writing Vector3(float.PositiveInfinity, float.PositiveInfinity, float.PositiveInfinity). |
| [right](Vector3-right.md) | Shorthand for writing Vector3(1, 0, 0). |
| [up](Vector3-up.md) | Shorthand for writing Vector3(0, 1, 0). |
| [zero](Vector3-zero.md) | Shorthand for writing Vector3(0, 0, 0). |

### Properties

| Property | Description |
| --- | --- |
| [magnitude](Vector3-magnitude.md) | Returns the length of this vector (Read Only). |
| [normalized](Vector3-normalized.md) | The unit vector in the direction of the current vector. |
| [sqrMagnitude](Vector3-sqrMagnitude.md) | Returns the squared length of this vector (Read Only). |
| [this[int]](Vector3.Index_operator.md) | Access the x, y, z components using [0], [1], [2] respectively. |
| [x](Vector3-x.md) | X component of the vector. |
| [y](Vector3-y.md) | Y component of the vector. |
| [z](Vector3-z.md) | Z component of the vector. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Vector3](Vector3-ctor.md) | Creates a new three-dimensional vector or point. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Vector3.Equals.md) | Checks if the given object is exactly equal to this vector. |
| [Set](Vector3.Set.md) | Set x, y and z components of an existing Vector3. |
| [ToString](Vector3.ToString.md) | Formats this vector as a string. |

### Static Methods

| Method | Description |
| --- | --- |
| [Angle](Vector3.Angle.md) | Calculates the angle between two vectors. |
| [ClampMagnitude](Vector3.ClampMagnitude.md) | Creates a copy of a given Vector3 with its magnitude clamped to a maximum length. |
| [Cross](Vector3.Cross.md) | Calculates the cross product of two three-dimensional vectors. |
| [Distance](Vector3.Distance.md) | Calculates the distance between two three-dimensional points. |
| [Dot](Vector3.Dot.md) | Calculates the dot product of two three-dimensional vectors defined in the same coordinate space. |
| [Lerp](Vector3.Lerp.md) | Interpolates linearly between two points. |
| [LerpUnclamped](Vector3.LerpUnclamped.md) | Interpolates linearly between two vectors, allowing extrapolation beyond the end points. |
| [Max](Vector3.Max.md) | Creates a vector that is made from the largest components of two vectors. |
| [Min](Vector3.Min.md) | Creates a vector that is made from the smallest components of two vectors. |
| [MoveTowards](Vector3.MoveTowards.md) | Moves vector incrementally towards a target point. |
| [Normalize](Vector3.Normalize.md) | Normalizes the magnitude of the current vector to 1 while maintaining the direction. |
| [OrthoNormalize](Vector3.OrthoNormalize.md) | Makes vectors normalized and orthogonal to each other. |
| [Project](Vector3.Project.md) | Projects a vector onto another vector. |
| [ProjectOnPlane](Vector3.ProjectOnPlane.md) | Projects a vector onto a plane. |
| [Reflect](Vector3.Reflect.md) | Reflects a vector off the plane defined by a normal vector. |
| [RotateTowards](Vector3.RotateTowards.md) | Rotates a vector current towards target. |
| [Scale](Vector3.Scale.md) | Multiplies two vectors component-wise. |
| [SignedAngle](Vector3.SignedAngle.md) | Calculates the signed angle between two vectors, using a third vector to determine the sign. |
| [Slerp](Vector3.Slerp.md) | Spherically interpolates between two three-dimensional vectors. |
| [SlerpUnclamped](Vector3.SlerpUnclamped.md) | Spherically interpolates between two vectors. |
| [SmoothDamp](Vector3.SmoothDamp.md) | Gradually changes a vector towards a desired goal over time. |

### Operators

| Operator | Description |
| --- | --- |
| [operator -](Vector3-operator_subtract.md) | Subtracts one vector from another. |
| [operator !=](Vector3-operator_ne.md) | Returns true if vectors are different. |
| [operator \*](Vector3-operator_multiply.md) | Multiplies a vector by a number. |
| [operator /](Vector3-operator_divide.md) | Divides a vector by a number. |
| [operator +](Vector3-operator_add.md) | Adds two three-dimensional vectors with component-wise addition. |
| [operator ==](Vector3-operator_eq.md) | Returns true if two vectors are approximately equal. |
