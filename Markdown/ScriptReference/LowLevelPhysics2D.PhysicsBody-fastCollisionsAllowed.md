---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody-fastCollisionsAllowed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody-fastCollisionsAllowed.html"
source_sha256: 63fc9fa9491f71130d5adfe4f05470070ee072a33306d985d21320d595696de0
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).fastCollisionsAllowed

## Declaration

```csharp
public bool fastCollisionsAllowed;
```

### Description

Treat this body as high speed object that performs continuous collision detection against dynamic and kinematic bodies, but not other high speed bodies.
Fast collision bodies should be used sparingly. They are not a solution for general dynamic-versus-dynamic continuous collision.
