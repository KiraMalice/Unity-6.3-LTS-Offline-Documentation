---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.GetRotationAxes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.GetRotationAxes.html"
source_sha256: f00410a7595237e02c99f4504f5c9e5456693ea7c2ca59f487cf4d6833fb1fca
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).GetRotationAxes

## Declaration

```csharp
public static Vector3 GetRotationAxes(LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transformPlane | The transform plane to use. |

### Returns

**Vector3**
The used rotation axes. 0 indicates an axis is ignored whereas 1 indicates the axis is used.

### Description

Get the used rotation axes, given the specified transform plane.
This is the inverse of [PhysicsMath.GetRotationIgnoredAxes](LowLevelPhysics2D.PhysicsMath.GetRotationIgnoredAxes.md).
