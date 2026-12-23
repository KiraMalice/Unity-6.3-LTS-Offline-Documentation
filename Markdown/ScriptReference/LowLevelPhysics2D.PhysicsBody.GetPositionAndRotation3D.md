---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.GetPositionAndRotation3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.GetPositionAndRotation3D.html"
source_sha256: 9c917ceff0e52e0eaedc2854d1ec21d76ced6f23a0ce0d8a23e8867a25e0e034
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).GetPositionAndRotation3D

## Declaration

```csharp
public void GetPositionAndRotation3D(Transform transform,
LowLevelPhysics2D.PhysicsWorld.TransformWriteMode transformWriteMode,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane,
out Vector3 position,
out Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The Transform object to be used as a reference when converting from 2D position/rotation to 3D position/rotation, usually the same as the TransformObject assigned to the PhysicsBody. |
| transformWriteMode | The transform write mode to use, usually the one currently assigned to the world is used. |
| transformPlane | The transform plane to use, usually the one currently assigned to the world is used. |
| position | The calculated output position. |
| rotation | The calculated output rotation. |

### Description

Get the full 3D position and rotation of the body given the specified [TransformWriteMode](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.md) and [TransformPlane](LowLevelPhysics2D.PhysicsWorld.TransformPlane.md).
Usually both the write-mode and transform-plane of the world the body is in would be used.
This can only be called when a [PhysicsBody.transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md) is assigned. Without this, an exception is thrown.
See [PhysicsWorld.transformWriteMode](LowLevelPhysics2D.PhysicsWorld-transformWriteMode.md) and [PhysicsWorld.transformPlane](LowLevelPhysics2D.PhysicsWorld-transformPlane.md).
