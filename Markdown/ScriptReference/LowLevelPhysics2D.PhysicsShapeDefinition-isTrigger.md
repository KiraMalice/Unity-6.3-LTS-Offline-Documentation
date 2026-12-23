---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-isTrigger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-isTrigger.html"
source_sha256: 8abea0d94ba1930c73c8c997406d1ea1f94c1f70b4ad0b1fe1d2e9ab86da2930
---

# [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition.md).isTrigger

## Declaration

```csharp
public bool isTrigger;
```

### Description

Enable/Disable being a trigger shape. A trigger shape generates overlap events but never generates a collision response.
Triggers do not collide with other triggers and do not have continuous collision, instead, use a ray or shape cast for those scenarios.
Triggers still contribute to the body mass if they have non-zero density.
The default is false.
