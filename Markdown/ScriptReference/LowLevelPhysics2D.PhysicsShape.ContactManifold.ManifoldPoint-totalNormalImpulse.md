---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-totalNormalImpulse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-totalNormalImpulse.html"
source_sha256: 7dd67dec8e276879e6ba591b0a3f9486f215fe758ef8929fbc688d3bcc07e0f2
---

# [PhysicsShape.ContactManifold.ManifoldPoint](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint.md).totalNormalImpulse

## Declaration

```csharp
public float totalNormalImpulse;
```

### Description

The total normal impulse applied across sub-stepping and restitution.
This includes the warm starting impulse, the sub-step delta impulse, and the restitution impulse.
This can be used to identify speculative contact points that had an interaction during the simulation step.
