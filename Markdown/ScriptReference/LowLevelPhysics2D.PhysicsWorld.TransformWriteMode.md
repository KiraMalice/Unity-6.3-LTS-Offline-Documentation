---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.html"
source_sha256: c208b1e494fd739598b7d49230c3c173bb8b011f093d3a4a14839c1da4e81f6a
---

# TransformWriteMode

enumeration

## Declaration

```csharp

```

### Description

Defines how the 2D Transforms from each [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) are written to the 3D Transform system.

### Properties

| Property | Description |
| --- | --- |
| [Off](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Off.md) | Transforms are never written. This is the fastest operation. |
| [Fast2D](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Fast2D.md) | Transforms are written but the rotation is converted to a UnityEngine.Quaternion where only a single axis is written, all others will be set to zero rotation. This is the fastest method of writing transforms however, any 3D rotations or rotations on the unused axis will be reset to zero. The rotational axis written to depends on the current TransformPlane selected with PhysicsWorld.transformPlane where it will always be perpendicular to the transform plane. |
| [Slow3D](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Slow3D.md) | Transforms are written but the rotation is converted to a UnityEngine.Quaternion where the rotation of the body transform is merged into the existing 3D rotation. This is the slowest method of writing transforms however, all 3D rotations are preserved. The rotational axis written to depends on the current TransformPlane selected with PhysicsWorld.transformPlane where it will always be perpendicular to the transform plane. |
