---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-density.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-density.html"
source_sha256: 3fc20893ad7b3dbf7137e2cee2756d681f02bbe8e8abbece3804a4a90b64e4b0
---

# [Collider2D](Collider2D.md).density

## Declaration

```csharp
public float density;
```

### Description

The density of the collider used to calculate its mass (when auto mass is enabled).

When using [Rigidbody2D.useAutoMass](Rigidbody2D-useAutoMass.md), increasing the collider density increases its
mass - as does increasing its area - as the collider mass is calculated as a product of density and area.  
  
Note that by default, [Rigidbody2D.useAutoMass](Rigidbody2D-useAutoMass.md) is disabled, so the mass of the collider is
set directly by [Rigidbody2D.mass](Rigidbody2D-mass.md), and this density value is ignored.  
  
Additional resources: [Rigidbody2D.mass](Rigidbody2D-mass.md), [Rigidbody2D.useAutoMass](Rigidbody2D-useAutoMass.md).
