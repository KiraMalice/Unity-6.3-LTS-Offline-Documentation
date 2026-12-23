---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.Create.html"
source_sha256: 015dfc2bdff949dff0cf59941be43001e1d9d8262da9319d637c6660e47e0f1d
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).Create

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsChain Create(LowLevelPhysics2D.PhysicsBody body,
LowLevelPhysics2D.ChainGeometry geometry,
LowLevelPhysics2D.PhysicsChainDefinition definition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| body | The body to attach the shape(s) to. |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| surfaceMaterial | The surface material to use. |

### Returns

**PhysicsChain**
The created shape.

### Description

Create a Chain of multiple shapes attached to the specified body which itself is within a world.
