---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyMassFromShapes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.ApplyMassFromShapes.html"
source_sha256: 7d89c80c96adf9a64643b27e9e9d0856ccfce421e07e4d6c2b2bba4d1fe37453
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).ApplyMassFromShapes

## Declaration

```csharp
public void ApplyMassFromShapes();
```

### Description

Typically a body will automatically calculate the [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md) using all the attached shapes.
The [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md) is automatically updated whenever a [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) is added, removed or modified.
When adding many shapes to a body, you can choose to stop this automatic calculation, therefore improving performance, by disabling [PhysicsShapeDefinition.startMassUpdate](LowLevelPhysics2D.PhysicsShapeDefinition-startMassUpdate.md) for each shape being added to the body.
This call will result in the [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md) being calculated using the currently added [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) so is typically called after many shapes are added if they have [PhysicsShapeDefinition.startMassUpdate](LowLevelPhysics2D.PhysicsShapeDefinition-startMassUpdate.md) disabled.
Alternately, if you wish to assign your own [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md) then disabling the automatic calculation also makes sense.
In either case, you must call this method or set [PhysicsBody.massConfiguration](LowLevelPhysics2D.PhysicsBody-massConfiguration.md) before any simulation step occurs otherwise the [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) will exhibit unstable collision behaviour.
The [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md) will be overwritten when calling [PhysicsBody.ApplyMassFromShapes](LowLevelPhysics2D.PhysicsBody.ApplyMassFromShapes.md), if [PhysicsBody.massConfiguration](LowLevelPhysics2D.PhysicsBody-massConfiguration.md) is set or when adding, removing or changing [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) with [PhysicsShapeDefinition.startMassUpdate](LowLevelPhysics2D.PhysicsShapeDefinition-startMassUpdate.md) enabled.
