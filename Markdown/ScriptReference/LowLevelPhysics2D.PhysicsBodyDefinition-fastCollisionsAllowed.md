---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBodyDefinition-fastCollisionsAllowed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBodyDefinition-fastCollisionsAllowed.html"
source_sha256: fa365513d55bc5d47af5f315f3c545bc65e0d8b3537f9aec1580175c30908898
---

# [PhysicsBodyDefinition](LowLevelPhysics2D.PhysicsBodyDefinition.md).fastCollisionsAllowed

## Declaration

```csharp
public bool fastCollisionsAllowed;
```

### Description

Treat this body as high speed object that performs continuous collision detection against dynamic and kinematic bodies, but not other high speed bodies.
Fast collision bodies should be used sparingly. They are not a solution for general dynamic-versus-dynamic continuous collision.
