---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.ToPosition2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.ToPosition2D.html"
source_sha256: 5a10f36e475cbc2651c67720339f3261a4886a36ac18cd3e135cc4e1e0ff49dd
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).ToPosition2D

## Declaration

```csharp
public static Vector2 ToPosition2D(Vector3 position,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The 3D position to transform. |
| transformPlane | The transform plane to use. |

### Returns

**Vector2**
The transformed position.

### Description

Transform a 3D position into a 2D position using the selected transform plane.
