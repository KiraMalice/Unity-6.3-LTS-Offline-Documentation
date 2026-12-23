---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleCollisionEvent-colliderComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleCollisionEvent-colliderComponent.html"
source_sha256: 6951af457f47d9dfb8271502fbb498c6ed887e64244b58be9ca7595823a1d699
---

# [ParticleCollisionEvent](ParticleCollisionEvent.md).colliderComponent

## Declaration

```csharp
public Component colliderComponent;
```

### Description

The [Collider](Collider.md) or [Collider2D](Collider2D.md) for the GameObject struck by the particles.

Cast the return value and test for null, if you expect both Collider and Collider2D components to be returned.
