---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.html"
source_sha256: 4f9de4ecbaf468b1b3e68f08b936bce3e1aee3ab55de535a43c0b1d33ecc1ee0
---

# Quaternion

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp

```

### Description

Quaternions are used to represent rotations.

A quaternion is a four-tuple of real numbers {x,y,z,w}. A quaternion is a mathematically convenient alternative to the euler angle representation. You can interpolate a quaternion without experiencing gimbal lock. You can also use a quaternion to concatenate a series of rotations into a single representation.  
  
Unity internally uses Quaternions to represent all rotations.  
  
In most cases, you can use existing rotations from methods such as [Transform.localRotation](Transform-localRotation.md) or [Transform.rotation](Transform-rotation.md) to construct new rotations. For example, use existing rotations to smoothly interpolate between two rotations.
The most used Quaternion functions are as follows:
[Quaternion.LookRotation](Quaternion.LookRotation.md), [Quaternion.Angle](Quaternion.Angle.md), [Quaternion.Euler](Quaternion.Euler.md), [Quaternion.Slerp](Quaternion.Slerp.md), [Quaternion.FromToRotation](Quaternion.FromToRotation.md), and [Quaternion.identity](Quaternion-identity.md).  
  
You can use the Quaternion.operator \* to rotate one rotation by another, or to rotate a vector by a rotation.  
  
Note that Unity expects Quaternions to be normalized.

### Static Properties

| Property | Description |
| --- | --- |
| [identity](Quaternion-identity.md) | The identity rotation (Read Only). |

### Properties

| Property | Description |
| --- | --- |
| [eulerAngles](Quaternion-eulerAngles.md) | Returns or sets the euler angle representation of the rotation in degrees. |
| [normalized](Quaternion-normalized.md) | Returns this quaternion with a magnitude of 1 (Read Only). |
| [this[int]](Quaternion.Index_operator.md) | Access the x, y, z, w components using [0], [1], [2], [3] respectively. |
| [w](Quaternion-w.md) | W component of the Quaternion. Do not directly modify quaternions. |
| [x](Quaternion-x.md) | X component of the Quaternion. Don't modify this directly unless you know quaternions inside out. |
| [y](Quaternion-y.md) | Y component of the Quaternion. Don't modify this directly unless you know quaternions inside out. |
| [z](Quaternion-z.md) | Z component of the Quaternion. Don't modify this directly unless you know quaternions inside out. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Quaternion](Quaternion-ctor.md) | Constructs new Quaternion with given x,y,z,w components. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Quaternion.Equals.md) | Performs exact binary comparison of each Quaternion component (x, y, z, w). |
| [Set](Quaternion.Set.md) | Set x, y, z and w components of an existing Quaternion. |
| [SetFromToRotation](Quaternion.SetFromToRotation.md) | Creates a rotation which rotates from fromDirection to toDirection. |
| [SetLookRotation](Quaternion.SetLookRotation.md) | Creates a rotation with the specified forward and upwards directions. |
| [ToAngleAxis](Quaternion.ToAngleAxis.md) | Converts a rotation to angle-axis representation. |
| [ToString](Quaternion.ToString.md) | Returns a formatted string for this quaternion. |

### Static Methods

| Method | Description |
| --- | --- |
| [Angle](Quaternion.Angle.md) | Returns the angle in degrees between two rotations a and b. The resulting angle ranges from 0 to 180. |
| [AngleAxis](Quaternion.AngleAxis.md) | Creates a rotation which rotates angle degrees around axis. |
| [Dot](Quaternion.Dot.md) | The dot product between two rotations. |
| [Euler](Quaternion.Euler.md) | Converts an input Euler angle rotation specified as three floats to a Quaternion. |
| [FromToRotation](Quaternion.FromToRotation.md) | Creates a rotation from fromDirection to toDirection. |
| [Inverse](Quaternion.Inverse.md) | Returns the Inverse of rotation. |
| [Lerp](Quaternion.Lerp.md) | Interpolates between a and b by t and normalizes the result afterwards. |
| [LerpUnclamped](Quaternion.LerpUnclamped.md) | Interpolates between a and b by t and normalizes the result afterwards. The parameter t is not clamped. |
| [LookRotation](Quaternion.LookRotation.md) | Creates a rotation with the specified forward and upwards directions. |
| [Normalize](Quaternion.Normalize.md) | Converts this quaternion to a quaternion with the same orientation but with a magnitude of 1.0. |
| [RotateTowards](Quaternion.RotateTowards.md) | Rotates a rotation from towards to. |
| [Slerp](Quaternion.Slerp.md) | Spherically linear interpolates between unit quaternions a and b by a ratio of t. |
| [SlerpUnclamped](Quaternion.SlerpUnclamped.md) | Spherically linear interpolates between unit quaternions a and b by t. |

### Operators

| Operator | Description |
| --- | --- |
| [operator \*](Quaternion-operator_multiply.md) | Combines rotations lhs and rhs. |
| [operator ==](Quaternion-operator_eq.md) | Are two quaternions equal to each other? |
