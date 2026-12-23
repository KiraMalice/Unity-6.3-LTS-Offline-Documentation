---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawCircle.html"
source_sha256: d64ccdb03c3e2423a3de71a77b27e336d44560906ecd0e1520f80a021802fd65
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DrawCircle

## Declaration

```csharp
public void DrawCircle(Vector2 center,
float radius,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The center of the circle in PhysicsWorld space. |
| radius | The radius of the circle. |
| color | The color to draw with. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw a Circle outline.
This is only used in the Unity Editor or in a Development Player.
For further information on the parameters.
See [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md).
