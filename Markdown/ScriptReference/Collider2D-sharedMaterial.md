---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-sharedMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-sharedMaterial.html"
source_sha256: a331cc99e04cd668116364e29aa34e3a4c53927e185f15db943aa7b3f0fc7a8f
---

# [Collider2D](Collider2D.md).sharedMaterial

## Declaration

```csharp
public PhysicsMaterial2D sharedMaterial;
```

### Description

The [PhysicsMaterial2D](PhysicsMaterial2D.md) that is applied to this collider.

If no [PhysicsMaterial2D](PhysicsMaterial2D.md) is specified then the [Rigidbody2D.sharedMaterial](Rigidbody2D-sharedMaterial.md) on the [Rigidbody2D](Rigidbody2D.md) that the collider is attached to is used. If the collider is not attached to a [Rigidbody2D](Rigidbody2D.md) or no [Rigidbody2D.sharedMaterial](Rigidbody2D-sharedMaterial.md) is specified then the global [PhysicsMaterial2D](PhysicsMaterial2D.md) is used. If no global [PhysicsMaterial2D](PhysicsMaterial2D.md) is specified then the defaults are: [PhysicsMaterial2D.friction](PhysicsMaterial2D-friction.md) = 0.4 and [PhysicsMaterial2D.bounciness](PhysicsMaterial2D-bounciness.md) = 0.  
  
In other words, a [PhysicsMaterial2D](PhysicsMaterial2D.md) specified on the [Collider2D](Collider2D.md) has priority over a [PhysicsMaterial2D](PhysicsMaterial2D.md) specified on a [Rigidbody2D](Rigidbody2D.md) which has priority over the global [PhysicsMaterial2D](PhysicsMaterial2D.md).  
  
Additional resources: [Rigidbody2D.sharedMaterial](Rigidbody2D-sharedMaterial.md) & [PhysicsMaterial2D](PhysicsMaterial2D.md).
