---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint2D-friction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint2D-friction.html"
source_sha256: a2bd54f8ea50e99dee53c1b1ec08180f222dad02341808b45708057b636aeb77
---

# [ContactPoint2D](ContactPoint2D.md).friction

## Declaration

```csharp
public float friction;
```

### Description

The effective friction used for the [ContactPoint2D](ContactPoint2D.md).

When two [Collider2D](Collider2D.md) come into contact, their [Collider2D.friction](Collider2D-friction.md) values combine.  
  
This property represents the combined friction and is used by the physics solver to calculate the collision response.  
  
Additional resources: [PhysicsMaterial2D.friction](PhysicsMaterial2D-friction.md), [ContactPoint2D.bounciness](ContactPoint2D-bounciness.md)
