---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-capsuleGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-capsuleGeometry.html"
source_sha256: 755f906439054af7f339d999f99ee32d76d82e96422483f92006f6ed06af503f
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).capsuleGeometry

## Declaration

```csharp
public LowLevelPhysics2D.CapsuleGeometry capsuleGeometry;
```

### Description

Get/Set the Capsule associated with this shape.
When getting the shape geometry, the shape type must match the geometry type otherwise an warning will be produced and an invalid geometry will be returned.
Setting the geometry will change the type of shape represented even if the shape type was different before.
Setting the geometry will also result in waking the body the shape is attached to.
