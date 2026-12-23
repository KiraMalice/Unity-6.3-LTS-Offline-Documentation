---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EdgeCollider2D-edgeRadius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EdgeCollider2D-edgeRadius.html"
source_sha256: 1cb3948f12c297275cbe07a08417cb846183307f00cec9873991fa68e052b176
---

# [EdgeCollider2D](EdgeCollider2D.md).edgeRadius

## Declaration

```csharp
public float edgeRadius;
```

### Description

Controls the radius of all edges created by the collider.

The edge radius controls a radius extending around the edge. When an edge has zero radius it is effectively infinitely thin. When an edge has a radius greater than zero, each edge acts like a 'capsule' shape with rounded ends.  
  
It is important to know that when using [Rigidbody2D.useAutoMass](Rigidbody2D-useAutoMass.md), changing the edge radius does not change the calculated [Rigidbody2D.mass](Rigidbody2D-mass.md) even though the collision area has changed. The mass is calculated as if the edge radius is zero i.e.not used.
