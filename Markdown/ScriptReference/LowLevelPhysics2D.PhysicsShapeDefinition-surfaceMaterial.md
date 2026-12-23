---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-surfaceMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-surfaceMaterial.html"
source_sha256: 4c4ef0937dc21f8e626e9a3e891705c19144ae08ada6e22e69dae5d18ee6e104
---

# [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition.md).surfaceMaterial

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.SurfaceMaterial surfaceMaterial;
```

### Description

The surface material for the shape comprising of many properties such as friction, bounciness, rolling resistance etc.

This is exposed directly as a field rather than a property as it is extremely unlikely to ever change and causes usability issues as a property.
