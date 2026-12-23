---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-point.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint-point.html"
source_sha256: 9630c9de1b217e6cba3b2a29276a583233d52d421da2d04ccd89df349a1f67d7
---

# [PhysicsShape.ContactManifold.ManifoldPoint](LowLevelPhysics2D.PhysicsShape.ContactManifold.ManifoldPoint.md).point

## Declaration

```csharp
public Vector2 point;
```

### Description

Location of the contact point in world space.
Subject to precision loss at large coordinates.
This point lags behind when contact recycling is used.
Preference should be to use anchorA and/or anchorB for game logic.
This is also known as the "clip" point.
