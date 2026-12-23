---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.GetRelativeMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.GetRelativeMatrix.html"
source_sha256: 3afba97b1902275b0eb18985b7eb15c338a97a014aea1a5e177772359f10f5ec
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).GetRelativeMatrix

## Declaration

```csharp
public static Matrix4x4 GetRelativeMatrix(Transform transformFrom,
Transform transformTo,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane,
bool useScale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transformFrom | The transform used as a reference to transform from. |
| transformTo | The transform used as a reference to transform to. |
| transformPlane | The transform plane to use. |
| useScale | If the returned matrix should include scale. |

### Returns

**Matrix4x4**
The calculated relative transformation matrix.

### Description

Get the relative transformation matrix between the two specified transforms using the specified transform plane.
