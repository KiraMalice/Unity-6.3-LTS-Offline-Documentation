---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ApplyWind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ApplyWind.html"
source_sha256: e8b981bca76f50a3031c9865f618d77d0defc65397cc13ca5e1c1f33ce79018b
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).ApplyWind

## Declaration

```csharp
public void ApplyWind(Vector2 force,
float drag,
float lift,
bool wake);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The wind velocity in world-space. |
| drag | The drag coefficient which is a force that opposes the relative velocity. |
| lift | The lift coefficient which is a force that is perpendicular to the relative velocity. |
| wake | Whether the shape body should be woken or not. |

### Description

Apply a wind force to the shape body using the density of air
This considers the projected area of the shape in the wind direction.
This also considers the relative velocity of the shape.
This only has an effect if the shape body is UnityEngine.RigidbodyType2D.Dynamic.
This only has an effect of shapes of type Circle, Capsule or Polygon.
