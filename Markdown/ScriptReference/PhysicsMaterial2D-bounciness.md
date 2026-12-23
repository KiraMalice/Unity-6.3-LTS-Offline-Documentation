---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterial2D-bounciness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterial2D-bounciness.html"
source_sha256: b01e860801dbda7fc4ab32dc895beb0c1fb93ce119527c311584dd9c33e5af3d
---

# [PhysicsMaterial2D](PhysicsMaterial2D.md).bounciness

## Declaration

```csharp
public float bounciness;
```

### Description

Coefficient of restitution.

Restitution (bounciness) is used to control how "elastic" a collision response is. A value of zero indicates no bounce at all while a value of one indicates perfect elasticity (approximately).  
  
**Note:** Values higher than one are allowed but will add "energy" to the collision response. Use caution, as this can cause a [Rigidbody2D](Rigidbody2D.md) to move quickly without limit, leading to simulation problems.
