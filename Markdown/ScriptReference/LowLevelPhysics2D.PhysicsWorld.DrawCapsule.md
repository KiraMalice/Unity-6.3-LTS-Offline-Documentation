---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawCapsule.html"
source_sha256: 205c5bd95c60fe6c278636654ae04a77cf136c98d4829e4cdf3ab15c5495f3d7
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DrawCapsule

## Declaration

```csharp
public void DrawCapsule(LowLevelPhysics2D.PhysicsTransform transform,
Vector2 center1,
Vector2 center2,
float radius,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform to use on the specified centers. |
| center1 | The local center of the first semi-circle. |
| center2 | The local center of the second semi-circle. |
| radius | The radius of the capsule. |
| color | The color to draw with. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw a Capsule outline.
This is only used in the Unity Editor or in a Development Player.
For further information on the parameters.
See [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md).
