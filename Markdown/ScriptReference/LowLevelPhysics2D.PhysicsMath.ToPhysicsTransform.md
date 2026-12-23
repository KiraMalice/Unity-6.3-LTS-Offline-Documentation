---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.ToPhysicsTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.ToPhysicsTransform.html"
source_sha256: c3e89cffaa9964ddffdf3f4aad746a2d9c3b16d185f1213c6a49d7e3df71a28d
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).ToPhysicsTransform

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsTransform ToPhysicsTransform(Transform transform,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The 3D transform to use. |
| transformPlane | The transform plane to use. |

### Returns

**PhysicsTransform**
The 2D transform.

### Description

Transform a 3D UnityEngine.Transform position and rotation to a 2D [PhysicsTransform](LowLevelPhysics2D.PhysicsTransform.md).
Scale is not part of a [PhysicsTransform](LowLevelPhysics2D.PhysicsTransform.md) therefore it is ignored.
