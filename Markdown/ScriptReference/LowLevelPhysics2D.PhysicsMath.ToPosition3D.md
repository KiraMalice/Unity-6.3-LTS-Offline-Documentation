---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.ToPosition3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.ToPosition3D.html"
source_sha256: 1089980472d72d083dd3e2e3c94d695c589c8522e77d03d7cf52d7aec02568cf
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).ToPosition3D

## Declaration

```csharp
public static Vector3 ToPosition3D(Vector2 position,
Vector3 reference,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The 2D position to transform. |
| reference | The 3D position used as a reference. |
| transformPlane | The transform plane to use. |

### Returns

**Vector3**
The transformed position.

### Description

Transform a 2D position into a 3D position using the selected transform plane.
