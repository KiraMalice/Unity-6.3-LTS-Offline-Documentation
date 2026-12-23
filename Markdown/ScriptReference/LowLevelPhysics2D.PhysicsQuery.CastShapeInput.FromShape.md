---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapeInput.FromShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapeInput.FromShape.html"
source_sha256: 2ac80393090b15c1682ef332147cda6691c3c74e744ed1a1d63d3d7a52640798
---

# [PhysicsQuery.CastShapeInput](LowLevelPhysics2D.PhysicsQuery.CastShapeInput.md).FromShape

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsQuery.CastShapeInput FromShape(LowLevelPhysics2D.PhysicsShape shape,
Vector2 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shape | The shape to use. |
| translation | The cast translation to use. |

### Description

Create a CastShapeInput the specified world shape. The geometry will automatically be translated into world-space.
