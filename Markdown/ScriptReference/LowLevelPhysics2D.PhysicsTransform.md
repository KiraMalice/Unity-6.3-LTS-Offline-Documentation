---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsTransform.html"
source_sha256: bdb1664ddd53c5b95f32d3b6ea64fe6f9f82b8f0b4cc8649311532e1d96444a0
---

# PhysicsTransform

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Represents a 2D transformation combining a translation and a [PhysicsRotate](LowLevelPhysics2D.PhysicsRotate.md).

### Static Properties

| Property | Description |
| --- | --- |
| [identity](LowLevelPhysics2D.PhysicsTransform-identity.md) | The identity transformation i.e. a transformation with no translation or rotation. |

### Properties

| Property | Description |
| --- | --- |
| [isValid](LowLevelPhysics2D.PhysicsTransform-isValid.md) | Check if the PhysicsTransform is valid (position is finite and PhysicsRotate.isValid). |
| [position](LowLevelPhysics2D.PhysicsTransform-position.md) | The translation for the transformation. |
| [rotation](LowLevelPhysics2D.PhysicsTransform-rotation.md) | The rotation for the transformation. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsTransform](LowLevelPhysics2D.PhysicsTransform-ctor.md) | Create an identity transform. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetPositionAndRotation](LowLevelPhysics2D.PhysicsTransform.GetPositionAndRotation.md) | Get both the position and rotation. |
| [InverseMultiplyTransform](LowLevelPhysics2D.PhysicsTransform.InverseMultiplyTransform.md) | Inverse Multiply the specified transform with the current transform. |
| [InverseTransformPoint](LowLevelPhysics2D.PhysicsTransform.InverseTransformPoint.md) | Inverse Transform a point using the current transform translation and rotation. |
| [MultiplyTransform](LowLevelPhysics2D.PhysicsTransform.MultiplyTransform.md) | Multiply the specified transform with the current transform. |
| [TransformPoint](LowLevelPhysics2D.PhysicsTransform.TransformPoint.md) | Transform a point using the current transform translation and rotation. |

### Operators

| Operator | Description |
| --- | --- |
| [PhysicsTransform](LowLevelPhysics2D.PhysicsTransform-operator_Vector2.md) | Implicit conversion of a UnityEngine.Vector2 that represents a translation transformation with no rotation. |
| [PhysicsTransform](LowLevelPhysics2D.PhysicsTransform-operator_PhysicsRotate.md) | Implicit conversion of a PhysicsRotate that represents a rotation transformation with no translation. |
