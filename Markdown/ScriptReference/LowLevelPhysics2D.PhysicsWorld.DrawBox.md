---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawBox.html"
source_sha256: 3e1fa10ca642df903f6397b7c820b365afc3218c985af85d6090fe1d4d3184d7
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DrawBox

## Declaration

```csharp
public void DrawBox(LowLevelPhysics2D.PhysicsTransform transform,
Vector2 size,
float radius,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to use on the specified points. |
| size | The size of the box. |
| radius | The radius of the box. |
| color | The color to draw with. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw a Box.
This is only used in the Unity Editor or in a Development Player.
