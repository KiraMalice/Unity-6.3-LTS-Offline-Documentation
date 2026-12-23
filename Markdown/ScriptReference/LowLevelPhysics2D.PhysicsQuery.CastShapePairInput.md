---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapePairInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapePairInput.html"
source_sha256: 968e450d0340e4d2e116dab41084cd02a0754e964371a3ff4a1b62177b36120d
---

# CastShapePairInput

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Cast two shape proxies against each other.
To use existing shape geometries, use the helper constructors that allow creation via a specific shape geometry type.

### Properties

| Property | Description |
| --- | --- |
| [canEncroach](LowLevelPhysics2D.PhysicsQuery.CastShapePairInput-canEncroach.md) | Allow cast shape proxies to encroach when initially touching. This only works if the radius is greater than zero. |
| [maxFraction](LowLevelPhysics2D.PhysicsQuery.CastShapePairInput-maxFraction.md) | The maximum fraction of the translation to consider in the range (0 to 1), typically 1. |
| [shapeProxyA](LowLevelPhysics2D.PhysicsQuery.CastShapePairInput-shapeProxyA.md) | A proxy to the shape A. |
| [shapeProxyB](LowLevelPhysics2D.PhysicsQuery.CastShapePairInput-shapeProxyB.md) | A proxy to the shape B. |
| [transformA](LowLevelPhysics2D.PhysicsQuery.CastShapePairInput-transformA.md) | The world transform for shape A |
| [transformB](LowLevelPhysics2D.PhysicsQuery.CastShapePairInput-transformB.md) | The world transform for shape B |
| [translationB](LowLevelPhysics2D.PhysicsQuery.CastShapePairInput-translationB.md) | Translation of the shape proxy B. |
