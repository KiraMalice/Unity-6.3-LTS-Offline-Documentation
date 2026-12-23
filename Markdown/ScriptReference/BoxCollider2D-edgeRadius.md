---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoxCollider2D-edgeRadius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoxCollider2D-edgeRadius.html"
source_sha256: 97dac119386f1038245b413bcc3c127abffa605eaa3a9fe36da872b1e929373f
---

# [BoxCollider2D](BoxCollider2D.md).edgeRadius

## Declaration

```csharp
public float edgeRadius;
```

### Description

Controls the radius of all edges created by the collider.

The edge radius controls a radius extending around all edges of the box. When an edge has zero radius it is effectively infinitely thin. When an edge has a radius greater than zero, each edge acts like a 'capsule' shape with rounded ends. This results in a box with rounded corners.  
  
It is important to know that when using [Rigidbody2D.useAutoMass](Rigidbody2D-useAutoMass.md), changing the edge radius does not change the calculated [Rigidbody2D.mass](Rigidbody2D-mass.md) even though the collision area has changed. The mass is calculated as if the edge radius is zero i.e.not used.
