---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody-worldCenterOfMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody-worldCenterOfMass.html"
source_sha256: 833839a9517d7ea7dc026ecc80f31bada1d16e7675acb161488d175d435392d8
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).worldCenterOfMass

## Declaration

```csharp
public Vector2 worldCenterOfMass;
```

### Description

Get the center of mass position of the body in world space.
This can be accessed as a union of [PhysicsBody.mass](LowLevelPhysics2D.PhysicsBody-mass.md), [PhysicsBody.rotationalInertia](LowLevelPhysics2D.PhysicsBody-rotationalInertia.md) and [PhysicsBody.localCenterOfMass](LowLevelPhysics2D.PhysicsBody-localCenterOfMass.md) using [PhysicsBody.massConfiguration](LowLevelPhysics2D.PhysicsBody-massConfiguration.md).
