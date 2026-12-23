---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.GetRotationIgnoredAxes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.GetRotationIgnoredAxes.html"
source_sha256: e77c612a456f846c07584a14cc2543ef2d73b835e5d203ded47c9ee6233c68b9
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).GetRotationIgnoredAxes

## Declaration

```csharp
public static Vector3 GetRotationIgnoredAxes(LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transformPlane | The transform plane to use. |

### Returns

**Vector3**
The ignored rotation axes. 0 indicates an axis is used whereas 1 indicates the axis is ignored.

### Description

Get the ignored rotation axes, given the specified transform plane.
This is the inverse of [PhysicsMath.GetRotationAxes](LowLevelPhysics2D.PhysicsMath.GetRotationAxes.md).
