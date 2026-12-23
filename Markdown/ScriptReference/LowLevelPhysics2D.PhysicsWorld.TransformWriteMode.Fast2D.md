---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Fast2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Fast2D.html"
source_sha256: e303b800ae8f25e7d21648d186ddedaa672f2b14e8dbbf425f5d0bba6e6d3cb1
---

# [PhysicsWorld.TransformWriteMode](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.md).Fast2D

## Declaration

```csharp

```

### Description

Transforms are written but the rotation is converted to a UnityEngine.Quaternion where only a single axis is written, all others will be set to zero rotation.
This is the fastest method of writing transforms however, any 3D rotations or rotations on the unused axis will be reset to zero.
The rotational axis written to depends on the current [TransformPlane](LowLevelPhysics2D.PhysicsWorld.TransformPlane.md) selected with [PhysicsWorld.transformPlane](LowLevelPhysics2D.PhysicsWorld-transformPlane.md) where it will always be perpendicular to the transform plane.
