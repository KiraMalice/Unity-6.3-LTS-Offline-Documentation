---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRotate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRotate.html"
source_sha256: 7e60ff68d4a7e4449223b4c080d0bf198dbd08728f28a6d03493c45b6f86f05a
---

# PhysicsRotate

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

  

Implements interfaces:[ISerializationCallbackReceiver](ISerializationCallbackReceiver.md)

## Declaration

```csharp

```

### Description

Represents a 2D rotation.

### Static Properties

| Property | Description |
| --- | --- |
| [down](LowLevelPhysics2D.PhysicsRotate-down.md) | A rotation of -PI/2 Radians (-90 Degrees or +270 Degrees). |
| [identity](LowLevelPhysics2D.PhysicsRotate-identity.md) | The identity rotation i.e. no rotation. |
| [left](LowLevelPhysics2D.PhysicsRotate-left.md) | A rotation of +PI Radians (+/- 180 Degrees). |
| [right](LowLevelPhysics2D.PhysicsRotate-right.md) | A rotation of zero Radians. This is the same as identity. See PhysicsRotate.identity. |
| [up](LowLevelPhysics2D.PhysicsRotate-up.md) | A rotation of +PI/2 Radians (+90 Degrees). |

### Properties

| Property | Description |
| --- | --- |
| [angle](LowLevelPhysics2D.PhysicsRotate-angle.md) | Get the angle which this rotation represents, in radians. |
| [cos](LowLevelPhysics2D.PhysicsRotate-cos.md) | The cosine of the rotation angle. |
| [direction](LowLevelPhysics2D.PhysicsRotate-direction.md) | The rotation direction where X = cos(angle) and Y = sin(angle). This should always be normalized otherwise warnings will be produced when used, however this is not enforced. See PhysicsRotate.isNormalized and PhysicsRotate.Normalized. |
| [isNormalized](LowLevelPhysics2D.PhysicsRotate-isNormalized.md) | Is the rotation normalized? If not, it should be normalized using PhysicsRotate.Normalized. |
| [isValid](LowLevelPhysics2D.PhysicsRotate-isValid.md) | Check if the rotation is valid (not NaN and Normalized). |
| [sin](LowLevelPhysics2D.PhysicsRotate-sin.md) | The sine of the rotation angle. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsRotate](LowLevelPhysics2D.PhysicsRotate-ctor.md) | Create an identity rotation. |

### Public Methods

| Method | Description |
| --- | --- |
| [AngularVelocity](LowLevelPhysics2D.PhysicsRotate.AngularVelocity.md) | Calculate the angular velocity necessary to rotate the current rotation and the specified rotation over a given time. |
| [GetMatrix](LowLevelPhysics2D.PhysicsRotate.GetMatrix.md) | Calculate a rotation UnityEngine.Matrix4x4 using the specified transform plane. |
| [GetRelativeAngle](LowLevelPhysics2D.PhysicsRotate.GetRelativeAngle.md) | Get the relative angle between this rotation and the specified rotation. The limits of this are +/- PhysicsMath.PI. |
| [IntegrateRotation](LowLevelPhysics2D.PhysicsRotate.IntegrateRotation.md) | Integrate the rotation using the specified angle change. |
| [InverseMultiplyRotation](LowLevelPhysics2D.PhysicsRotate.InverseMultiplyRotation.md) | Inverse Multiply a rotation with this rotation. |
| [InverseRotateVector](LowLevelPhysics2D.PhysicsRotate.InverseRotateVector.md) | Inverse Rotate a vector. |
| [LerpRotation](LowLevelPhysics2D.PhysicsRotate.LerpRotation.md) | Calculate the normalized linear interpolation of this rotation and the specified rotation using the specified interval. |
| [MultiplyRotation](LowLevelPhysics2D.PhysicsRotate.MultiplyRotation.md) | Multiply a rotation with this rotation. |
| [Normalized](LowLevelPhysics2D.PhysicsRotate.Normalized.md) | Create a normalized rotation. |
| [Rotate](LowLevelPhysics2D.PhysicsRotate.Rotate.md) | Rotate the rotation by the specified angle. |
| [RotateVector](LowLevelPhysics2D.PhysicsRotate.RotateVector.md) | Rotate a vector. |

### Static Methods

| Method | Description |
| --- | --- |
| [UnwindAngle](LowLevelPhysics2D.PhysicsRotate.UnwindAngle.md) | Convert any angle into the range [-pi, pi]. |
