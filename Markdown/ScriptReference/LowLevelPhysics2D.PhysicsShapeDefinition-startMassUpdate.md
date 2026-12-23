---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-startMassUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-startMassUpdate.html"
source_sha256: 697d2bd227669e4deb36c8ba021ee55922f10a502236e67cefcd9b43b965b4ce
---

# [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition.md).startMassUpdate

## Declaration

```csharp
public bool startMassUpdate;
```

### Description

Should the body update its mass properties when this shape is created.
Disabling this improves performance when multiple shapes are being added to the same body.
The mass of a body can then be explicitly updated by calling [PhysicsBody.ApplyMassFromShapes](LowLevelPhysics2D.PhysicsBody.ApplyMassFromShapes.md)  
  
 See [PhysicsShape.startMassUpdate](LowLevelPhysics2D.PhysicsShape-startMassUpdate.md).
