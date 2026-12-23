---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-startMassUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-startMassUpdate.html"
source_sha256: 4a28534ae0825ea40421dd830fac0aeb96aed7200df49763ebe0eb57c06bb0a1
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).startMassUpdate

## Declaration

```csharp
public bool startMassUpdate;
```

### Description

Should the body update its mass properties when this shape is created.
Disabling this improves performance when multiple shapes are being added to the same body.
The mass of a body can then be explicitly updated by calling [PhysicsBody.ApplyMassFromShapes](LowLevelPhysics2D.PhysicsBody.ApplyMassFromShapes.md)  
  
 See [PhysicsShapeDefinition.startMassUpdate](LowLevelPhysics2D.PhysicsShapeDefinition-startMassUpdate.md).
