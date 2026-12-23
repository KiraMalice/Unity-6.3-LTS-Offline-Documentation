---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.html"
source_sha256: fd5ff3ff01cd351656fc1dfaaefc56ba4509aecfbe773c54310bdaa18151f065
---

# PhysicsMath

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A set of mathematical operations that are useful for physics.
These operations do not form a fully comprehensive mathematics library, they simply provide operations that are usually required when interacting with physics.

### Static Properties

| Property | Description |
| --- | --- |
| [PI](LowLevelPhysics2D.PhysicsMath.PI.md) | Get the value of PI used internally by the physics system. Using this will help with determinism. |
| [TAU](LowLevelPhysics2D.PhysicsMath.TAU.md) | Get the value of tau (2 \* PI) used internally by the physics system. Using this will help with determinism. |

### Static Methods

| Method | Description |
| --- | --- |
| [AngularVelocityToQuaternion](LowLevelPhysics2D.PhysicsMath.AngularVelocityToQuaternion.md) | Calculate a UnityEngine.Quaternion given a 2D angular velocity and a time to integrate over using the selected transform plane. |
| [Atan2](LowLevelPhysics2D.PhysicsMath.Atan2.md) | Calculate the arc-tangent i.e. the angle of the provided slope y/x. This operates as deterministically as possible across platforms. |
| [CosSin](LowLevelPhysics2D.PhysicsMath.CosSin.md) | Calculate both the Cosine and Sine of the specified angle. |
| [GetRelativeMatrix](LowLevelPhysics2D.PhysicsMath.GetRelativeMatrix.md) | Get the relative transformation matrix between the two specified transforms using the specified transform plane. |
| [GetRotationAxes](LowLevelPhysics2D.PhysicsMath.GetRotationAxes.md) | Get the used rotation axes, given the specified transform plane. This is the inverse of PhysicsMath.GetRotationIgnoredAxes. |
| [GetRotationIgnoredAxes](LowLevelPhysics2D.PhysicsMath.GetRotationIgnoredAxes.md) | Get the ignored rotation axes, given the specified transform plane. This is the inverse of PhysicsMath.GetRotationAxes. |
| [GetTranslationAxes](LowLevelPhysics2D.PhysicsMath.GetTranslationAxes.md) | Get the used translation axes, given the specified transform plane. This is the inverse of PhysicsMath.GetTranslationIgnoredAxes. |
| [GetTranslationIgnoredAxes](LowLevelPhysics2D.PhysicsMath.GetTranslationIgnoredAxes.md) | Get the ignored translation axes, given the specified transform plane. This is the inverse of PhysicsMath.GetTranslationAxes. |
| [GetTranslationIgnoredAxis](LowLevelPhysics2D.PhysicsMath.GetTranslationIgnoredAxis.md) | Get the ignored translation axis, given the specified transform plane. |
| [MaxAbsComponent](LowLevelPhysics2D.PhysicsMath.MaxAbsComponent.md) | Get the maximum absolute value component from the specified vector. |
| [MinAbsComponent](LowLevelPhysics2D.PhysicsMath.MinAbsComponent.md) | Get the minimum absolute value component from the specified vector. |
| [SpringDamper](LowLevelPhysics2D.PhysicsMath.SpringDamper.md) | Calculate a one-dimensional mass-spring-damper simulation which drives towards a zero translation. You can then compute the new position using: "translation += newSpeed \* deltaTime;" |
| [Swizzle](LowLevelPhysics2D.PhysicsMath.Swizzle.md) | Transform a 3D position into a 3D position using the selected transform plane. |
| [ToDegrees](LowLevelPhysics2D.PhysicsMath.ToDegrees.md) | Convert radians to degrees. This operates as deterministically as possible across platforms. See PhysicsMath.ToRadians. |
| [ToPhysicsTransform](LowLevelPhysics2D.PhysicsMath.ToPhysicsTransform.md) | Transform a 3D UnityEngine.Transform position and rotation to a 2D PhysicsTransform. Scale is not part of a PhysicsTransform therefore it is ignored. |
| [ToPosition2D](LowLevelPhysics2D.PhysicsMath.ToPosition2D.md) | Transform a 3D position into a 2D position using the selected transform plane. |
| [ToPosition3D](LowLevelPhysics2D.PhysicsMath.ToPosition3D.md) | Transform a 2D position into a 3D position using the selected transform plane. |
| [ToRadians](LowLevelPhysics2D.PhysicsMath.ToRadians.md) | Convert degrees to radians. This operates as deterministically as possible across platforms. See PhysicsMath.ToDegrees. |
| [ToRotation2D](LowLevelPhysics2D.PhysicsMath.ToRotation2D.md) | Transform a 3D rotation into a 2D angle using the selected transform plane. |
| [ToRotationFast3D](LowLevelPhysics2D.PhysicsMath.ToRotationFast3D.md) | Transform a 2D angle into a 3D rotation using the selected transform plane (Fast). The transformation is fast because the rotation is simplified by the fact that only a single axis of rotation is handled. All other axis rotations are reset to zero. |
| [ToRotationSlow3D](LowLevelPhysics2D.PhysicsMath.ToRotationSlow3D.md) | Transform a 2D angle into a 3D rotation using the selected transform plane (Slow). The transformation is slower because the rotation is more complex due to the fact that changing a single axis of rotation requires it to not affect any other axis rotations. |
