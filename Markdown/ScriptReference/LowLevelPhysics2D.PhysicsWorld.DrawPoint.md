---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawPoint.html"
source_sha256: 5a766974e81e738ed4a39f266524c51d11ba0bcb83fda9055d0af79e4d25b38d
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DrawPoint

## Declaration

```csharp
public void DrawPoint(Vector2 position,
float radius,
Color color,
float lifetime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the point in PhysicsWorld space. |
| radius | The radius of the point, in pixels (approximately). |
| color | The color to draw with. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |

### Description

Draw a Point.
This is only used in the Unity Editor or in a Development Player.
A Point is similar to a filled Circle except the radius here is specified in pixels rather than world units.
See [PhysicsWorld.DrawCircle](LowLevelPhysics2D.PhysicsWorld.DrawCircle.md).
