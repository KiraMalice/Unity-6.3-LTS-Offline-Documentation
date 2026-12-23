---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint2D-bounciness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint2D-bounciness.html"
source_sha256: ab37f674b063f7684acdc6d132a86f91567675dfe6c5ee1ab74f0cf3c91a8b3a
---

# [ContactPoint2D](ContactPoint2D.md).bounciness

## Declaration

```csharp
public float bounciness;
```

### Description

The effective bounciness used for the [ContactPoint2D](ContactPoint2D.md).

When two [Collider2D](Collider2D.md) come into contact, both their [Collider2D.bounciness](Collider2D-bounciness.md) values are combined.  
  
This property provides the result of that combination and is used by the physics solver when calculating a collision response.  
  
Additional resources: [PhysicsMaterial2D.bounciness](PhysicsMaterial2D-bounciness.md), [ContactPoint2D.friction](ContactPoint2D-friction.md)
