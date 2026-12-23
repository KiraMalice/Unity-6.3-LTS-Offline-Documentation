---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-mass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-mass.html"
source_sha256: 2db03096e6b4a85febd94bf22007a1ddf754f267a34022b8bf04d44753db3a39
---

# [Rigidbody2D](Rigidbody2D.md).mass

## Declaration

```csharp
public float mass;
```

### Description

Mass of the Rigidbody.

The mass is given in arbitrary units, but the basic physical principles of mass apply. Newton's classic equation `force = mass x acceleration`, demonstrates that the larger an object's mass, the more force it requires to accelerate it to a given velocity. Mass also affects momentum, which is significant during collisions; an object with large mass will be moved less by a collision than an object with lower mass.  
  
The mass can also be automatically calculated when [useAutoMass](Rigidbody2D-useAutoMass.md) is true. In this case, you cannot set the mass property directly.  
  
Additional resources: [useAutoMass](Rigidbody2D-useAutoMass.md).
