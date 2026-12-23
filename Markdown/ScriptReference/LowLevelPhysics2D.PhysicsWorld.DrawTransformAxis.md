---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawTransformAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawTransformAxis.html"
source_sha256: af71fff19b1cbc5a32ce346247df29825993eb8c70d111bc513557d4d5541b3d
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DrawTransformAxis

## Declaration

```csharp
public void DrawTransformAxis(LowLevelPhysics2D.PhysicsTransform transform,
float scale,
float lifetime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The Transform axis to draw. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |

### Description

Draw a Transform axis.
This is only used in the Unity Editor or in a Development Player.
