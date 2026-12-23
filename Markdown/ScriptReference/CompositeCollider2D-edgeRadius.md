---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CompositeCollider2D-edgeRadius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CompositeCollider2D-edgeRadius.html"
source_sha256: 2a2486154a817339ce8ec17678dbc4a62755ed35e7fcee6a876c24eaa2c15997
---

# [CompositeCollider2D](CompositeCollider2D.md).edgeRadius

## Declaration

```csharp
public float edgeRadius;
```

### Description

Controls the radius of all edges created by the Collider.

The edge radius controls a radius extending around all edges of the Composite Collider. When an edge has zero radius it is effectively infinitely thin. When an edge has a radius greater than zero, each edge acts like a capsule shape with rounded ends. This results in a Composite Collider with rounded corners.  
  
It is important to know that when using [Rigidbody2D.useAutoMass](Rigidbody2D-useAutoMass.md), changing the edge radius does not change the calculated [Rigidbody2D.mass](Rigidbody2D-mass.md) even though the collision area has changed. The mass is calculated as if the edge radius is zero i.e. not used.
