---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawLine.html"
source_sha256: 506841db0e3a4bd5b0493b74806cca339d3e7fa95cc24e88acaaf02e5f3d704a
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DrawLine

## Declaration

```csharp
public void DrawLine(Vector2 point0,
Vector2 point1,
Color color,
float lifetime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point0 | The start of the line. |
| point1 | The end of the line. |
| color | The color to draw with. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |

### Description

Draw a Line.
This is only used in the Unity Editor or in a Development Player.
