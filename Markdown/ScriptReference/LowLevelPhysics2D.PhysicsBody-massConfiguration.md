---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody-massConfiguration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody-massConfiguration.html"
source_sha256: 9377e80c89d1d11367c7d19a9446ef19cc300a060abbbabb5fd70b57b94cd7a5
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).massConfiguration

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsBody.MassConfiguration massConfiguration;
```

### Description

The body mass configuration comprised of the [PhysicsBody.mass](LowLevelPhysics2D.PhysicsBody-mass.md), [PhysicsBody.rotationalInertia](LowLevelPhysics2D.PhysicsBody-rotationalInertia.md) and [PhysicsBody.localCenterOfMass](LowLevelPhysics2D.PhysicsBody-localCenterOfMass.md).
Normally this is computed automatically as each [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) is added, removed or changed on a body.
This will automatically change if the body type changes, for instance, a Static or Kinematic body always have zero mass and rotational inertia.
The individual properties of the [PhysicsBody.massConfiguration](LowLevelPhysics2D.PhysicsBody-massConfiguration.md) and be accessed using [PhysicsBody.mass](LowLevelPhysics2D.PhysicsBody-mass.md), [PhysicsBody.rotationalInertia](LowLevelPhysics2D.PhysicsBody-rotationalInertia.md) and [PhysicsBody.localCenterOfMass](LowLevelPhysics2D.PhysicsBody-localCenterOfMass.md).
The [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md) will be overwritten when setting this property or if [PhysicsBody.ApplyMassFromShapes](LowLevelPhysics2D.PhysicsBody.ApplyMassFromShapes.md) is called or when adding, removing or changing [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) with [PhysicsShapeDefinition.startMassUpdate](LowLevelPhysics2D.PhysicsShapeDefinition-startMassUpdate.md) enabled.
