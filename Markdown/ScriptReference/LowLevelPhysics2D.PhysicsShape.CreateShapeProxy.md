---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.CreateShapeProxy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.CreateShapeProxy.html"
source_sha256: 4a40cc9bd5738851e25bacab64c1edabeefec3b13a430abfdc9aa0839b1e1ec8
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).CreateShapeProxy

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ShapeProxy CreateShapeProxy(bool useWorldSpace);
```

### Parameters

| Parameter | Description |
| --- | --- |
| useWorldSpace | Whether to create the shape proxy in world-space or not. World-space will transform by the body origin the shape is attached to. |

### Description

Create a shape proxy from the shape.
