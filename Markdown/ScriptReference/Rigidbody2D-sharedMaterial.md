---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-sharedMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-sharedMaterial.html"
source_sha256: 77c40d07155d7014565c916b4a7c2f0b66dc21b2b072ff18c020030b4dc6af77
---

# [Rigidbody2D](Rigidbody2D.md).sharedMaterial

## Declaration

```csharp
public PhysicsMaterial2D sharedMaterial;
```

### Description

The [PhysicsMaterial2D](PhysicsMaterial2D.md) that is applied to all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md).

The [PhysicsMaterial2D](PhysicsMaterial2D.md) specified here is applied to all attached [Collider2D](Collider2D.md) unless the [Collider2D](Collider2D.md) specify their own [PhysicsMaterial2D](PhysicsMaterial2D.md) in [Collider2D.sharedMaterial](Collider2D-sharedMaterial.md). If no [Collider2D.sharedMaterial](Collider2D-sharedMaterial.md) or [Rigidbody2D.sharedMaterial](Rigidbody2D-sharedMaterial.md) is specified then the global [PhysicsMaterial2D](PhysicsMaterial2D.md) is used. If no global [PhysicsMaterial2D](PhysicsMaterial2D.md) is specified then the defaults are: [PhysicsMaterial2D.friction](PhysicsMaterial2D-friction.md) = 0.4 and [PhysicsMaterial2D.bounciness](PhysicsMaterial2D-bounciness.md) = 0.  
  
In other words, a [PhysicsMaterial2D](PhysicsMaterial2D.md) specified on the [Collider2D](Collider2D.md) has priority over a [PhysicsMaterial2D](PhysicsMaterial2D.md) specified on a [Rigidbody2D](Rigidbody2D.md) which has priority over the global [PhysicsMaterial2D](PhysicsMaterial2D.md).  
  
Additional resources: [Collider2D.sharedMaterial](Collider2D-sharedMaterial.md) & [PhysicsMaterial2D](PhysicsMaterial2D.md).
