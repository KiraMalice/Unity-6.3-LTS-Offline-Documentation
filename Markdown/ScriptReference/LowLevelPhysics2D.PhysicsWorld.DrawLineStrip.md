---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawLineStrip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawLineStrip.html"
source_sha256: 8109b62f4361d3f5cff64ad1a1fa0d5c891fa9af6f98ffbee3041373d42f1bbb
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DrawLineStrip

## Declaration

```csharp
public void DrawLineStrip(LowLevelPhysics2D.PhysicsTransform transform,
ReadOnlySpan<Vector2> vertices,
bool loop,
Color color,
float lifetime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to use on the specified vertices. |
| vertices | The vertices defining the lines. A minimum of two vertices must be present. |
| loop | Should the first and last vertices be joined by a line? |
| color | The color to draw with. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |

### Description

Draw a set of vertices as lines joined to each other.
This is only used in the Unity Editor or in a Development Player.
