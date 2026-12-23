---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Slow3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Slow3D.html"
source_sha256: 6b9c9d922366e19bb2f155fa65295a4ff2761fd88d530a918d3b5a836490d4a2
---

# [PhysicsWorld.TransformWriteMode](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.md).Slow3D

## Declaration

```csharp

```

### Description

Transforms are written but the rotation is converted to a UnityEngine.Quaternion where the rotation of the body transform is merged into the existing 3D rotation.
This is the slowest method of writing transforms however, all 3D rotations are preserved.
The rotational axis written to depends on the current [TransformPlane](LowLevelPhysics2D.PhysicsWorld.TransformPlane.md) selected with [PhysicsWorld.transformPlane](LowLevelPhysics2D.PhysicsWorld-transformPlane.md) where it will always be perpendicular to the transform plane.
