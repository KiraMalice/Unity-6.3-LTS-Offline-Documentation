---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.ToRotationFast3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.ToRotationFast3D.html"
source_sha256: 4ed6fdd6d2c306b5902933c85bd133de3955d66518f7ca78f5b3da6d1df3c9ee
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).ToRotationFast3D

## Declaration

```csharp
public static Quaternion ToRotationFast3D(float angle,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angle | The 2D angle to transform in radians. |
| transformPlane | The transform plane to use. |

### Returns

**Quaternion**
The transformed rotation.

### Description

Transform a 2D angle into a 3D rotation using the selected transform plane (Fast).
The transformation is fast because the rotation is simplified by the fact that only a single axis of rotation is handled. All other axis rotations are reset to zero.
