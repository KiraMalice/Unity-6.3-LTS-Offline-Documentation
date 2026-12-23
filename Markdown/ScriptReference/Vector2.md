---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.html"
source_sha256: 8697f94a61156e92db179d4f6eef2b5b9dc1953baafe3c65d1e4477e5caab8b5
---

# Vector2

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Representation of 2D vectors and points.

This structure is used in some places to represent 2D positions and vectors (e.g. texture
coordinates in a [Mesh](Mesh.md) or texture offsets in [Material](Material.md)). In the majority of other cases a Vector3
is used.

### Static Properties

| Property | Description |
| --- | --- |
| [down](Vector2-down.md) | Shorthand for writing Vector2(0, -1). |
| [left](Vector2-left.md) | Shorthand for writing Vector2(-1, 0). |
| [negativeInfinity](Vector2-negativeInfinity.md) | Shorthand for writing Vector2(float.NegativeInfinity, float.NegativeInfinity). |
| [one](Vector2-one.md) | Shorthand for writing Vector2(1, 1). |
| [positiveInfinity](Vector2-positiveInfinity.md) | Shorthand for writing Vector2(float.PositiveInfinity, float.PositiveInfinity). |
| [right](Vector2-right.md) | Shorthand for writing Vector2(1, 0). |
| [up](Vector2-up.md) | Shorthand for writing Vector2(0, 1). |
| [zero](Vector2-zero.md) | Shorthand for writing Vector2(0, 0). |

### Properties

| Property | Description |
| --- | --- |
| [magnitude](Vector2-magnitude.md) | Returns the length of this vector (Read Only). |
| [normalized](Vector2-normalized.md) | Returns a normalized vector based on the current vector. The normalized vector has a magnitude of 1 and is in the same direction as the current vector. Returns a zero vector If the current vector is too small to be normalized. |
| [sqrMagnitude](Vector2-sqrMagnitude.md) | Returns the squared length of this vector (Read Only). |
| [this[int]](Vector2.Index_operator.md) | Access the x or y component using [0] or [1] respectively. |
| [x](Vector2-x.md) | X component of the vector. |
| [y](Vector2-y.md) | Y component of the vector. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Vector2](Vector2-ctor.md) | Constructs a new vector with given x, y components. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Vector2.Equals.md) | Determines if the given vector is exactly equal to this vector. |
| [Set](Vector2.Set.md) | Set x and y components of an existing Vector2. |
| [ToString](Vector2.ToString.md) | Formats this vector as a string. |

### Static Methods

| Method | Description |
| --- | --- |
| [Angle](Vector2.Angle.md) | Gets the unsigned angle in degrees between from and to. |
| [ClampMagnitude](Vector2.ClampMagnitude.md) | Creates a copy of a given vector, with its magnitude clamped to a maximum length. |
| [Distance](Vector2.Distance.md) | Returns the distance between a and b. |
| [Dot](Vector2.Dot.md) | Calculates the dot product of two vectors. |
| [Lerp](Vector2.Lerp.md) | Linearly interpolates between vectors a and b by t. |
| [LerpUnclamped](Vector2.LerpUnclamped.md) | Linearly interpolates between vectors a and b by t. |
| [Max](Vector2.Max.md) | Creates a vector that is made from the largest components of two vectors. |
| [Min](Vector2.Min.md) | Creates a vector that is made from the smallest components of two vectors. |
| [MoveTowards](Vector2.MoveTowards.md) | Moves a point current towards target. |
| [Normalize](Vector2.Normalize.md) | Makes this vector have a magnitude of 1. |
| [Perpendicular](Vector2.Perpendicular.md) | Returns the 2D vector perpendicular to this 2D vector. The result is always rotated 90-degrees in a counter-clockwise direction for a 2D coordinate system where the positive Y axis goes up. |
| [Reflect](Vector2.Reflect.md) | Reflects a vector off the surface defined by a normal. |
| [Scale](Vector2.Scale.md) | Multiplies two vectors component-wise. |
| [SignedAngle](Vector2.SignedAngle.md) | Gets the signed angle in degrees between from and to. |
| [SmoothDamp](Vector2.SmoothDamp.md) | Gradually changes a vector towards a desired goal over time. |

### Operators

| Operator | Description |
| --- | --- |
| [operator -](Vector2-operator_subtract.md) | Subtracts one vector from another. |
| [operator \*](Vector2-operator_multiply.md) | Multiplies a vector by a number. |
| [operator /](Vector2-operator_divide.md) | Divides a vector by a number. |
| [operator +](Vector2-operator_add.md) | Adds two vectors. |
| [operator ==](Vector2-operator_eq.md) | Returns true if two vectors are approximately equal. |
| [Vector2](Vector2-operator_Vector3.md) | Converts a Vector3 to a Vector2. |
| [Vector3](Vector2-operator_Vector2.md) | Converts a Vector2 to a Vector3. |
