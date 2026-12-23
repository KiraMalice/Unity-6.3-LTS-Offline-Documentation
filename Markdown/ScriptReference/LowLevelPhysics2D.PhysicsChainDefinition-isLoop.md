---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChainDefinition-isLoop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChainDefinition-isLoop.html"
source_sha256: ec669a06ffc8e63c8b9f57e58c5f5c0a5340dee42e5dd526da392c3deec7234b
---

# [PhysicsChainDefinition](LowLevelPhysics2D.PhysicsChainDefinition.md).isLoop

## Declaration

```csharp
public bool isLoop;
```

### Description

Indicates a closed chain formed by connecting the first and last vertices specified.
When enabled, no ghost vertices should be defined in the [ChainGeometry.vertices](LowLevelPhysics2D.ChainGeometry-vertices.md) with all being used to define [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md) with the ghost vertices being calculated automatically to force a closed loop.
When disabled, the [ChainGeometry.vertices](LowLevelPhysics2D.ChainGeometry-vertices.md) should define [ChainSegmentGeometry.ghost1](LowLevelPhysics2D.ChainSegmentGeometry-ghost1.md) as the first vertex followed by at least two vertices or more defining the subsequent edges and finally a [ChainSegmentGeometry.ghost2](LowLevelPhysics2D.ChainSegmentGeometry-ghost2.md) vertex, therefore there must be at least 4 vertices.
