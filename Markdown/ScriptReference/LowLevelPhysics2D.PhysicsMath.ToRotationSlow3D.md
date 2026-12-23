---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.ToRotationSlow3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.ToRotationSlow3D.html"
source_sha256: a4bdf15d42fdf631c25e7ddac1f10c74589ad05872e29d4f9f309363be6fb98f
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).ToRotationSlow3D

## Declaration

```csharp
public static Quaternion ToRotationSlow3D(float angle,
Quaternion reference,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angle | The 2D angle to transform in radians. |
| reference | The 3D rotation used as a reference. |
| transformPlane | The transform plane to use. |

### Description

Transform a 2D angle into a 3D rotation using the selected transform plane (Slow).
The transformation is slower because the rotation is more complex due to the fact that changing a single axis of rotation requires it to not affect any other axis rotations.
