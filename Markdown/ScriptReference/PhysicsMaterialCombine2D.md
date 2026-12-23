---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterialCombine2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterialCombine2D.html"
source_sha256: 41d989f6d35cbcc512e56f9e93a602cd20a562b449d5c78418158d0605ef550a
---

# PhysicsMaterialCombine2D

enumeration

## Declaration

```csharp

```

### Description

Describes how [PhysicsMaterial2D](PhysicsMaterial2D.md) friction and bounciness are combined when two [Collider2D](Collider2D.md) come into contact.

When two [Collider2D](Collider2D.md) come into contact, each might has its own [PhysicsMaterial2D](PhysicsMaterial2D.md) assigned, and each with its own [PhysicsMaterial2D.friction](PhysicsMaterial2D-friction.md) and [PhysicsMaterial2D.bounciness](PhysicsMaterial2D-bounciness.md). To calculate the collision response, both friction and bounciness values must be combined using the [PhysicsMaterialCombine2D](PhysicsMaterialCombine2D.md) provides multiple algorithms.  
  
**Note:** Each [Collider2D](Collider2D.md) can have a unique [PhysicsMaterial2D](PhysicsMaterial2D.md) with different combine modes for friction and bounciness. When different modes are set, the mode with the highest priority is used in this order: [Maximum](PhysicsMaterialCombine2D.Maximum.md), [Minimum](PhysicsMaterialCombine2D.Minimum.md), [Multiply](PhysicsMaterialCombine2D.Multiply.md), [Mean](PhysicsMaterialCombine2D.Mean.md), and [Average](PhysicsMaterialCombine2D.Average.md). For example, if one [PhysicsMaterial2D](PhysicsMaterial2D.md) uses [Average](PhysicsMaterialCombine2D.Average.md) while the other uses [Maximum](PhysicsMaterialCombine2D.Maximum.md), the [Maximum](PhysicsMaterialCombine2D.Maximum.md) combine function is used because it has higher priority.  
  
Additional resources: [PhysicsMaterial2D.frictionCombine](PhysicsMaterial2D-frictionCombine.md), [PhysicsMaterial2D.bounceCombine](PhysicsMaterial2D-bounceCombine.md)

### Properties

| Property | Description |
| --- | --- |
| [Average](PhysicsMaterialCombine2D.Average.md) | Uses an Average algorithm when combining friction or bounciness. |
| [Mean](PhysicsMaterialCombine2D.Mean.md) | Uses a Geomtric Mean algorithm when combining friction or bounciness. |
| [Multiply](PhysicsMaterialCombine2D.Multiply.md) | Uses a Multiply algorithm when combining friction or bounciness i.e. the product of the two values is used. |
| [Minimum](PhysicsMaterialCombine2D.Minimum.md) | Uses a Minimum algorithm when combining friction or bounciness i.e. the minimum of the two values is used. |
| [Maximum](PhysicsMaterialCombine2D.Maximum.md) | Uses a Maximum algorithm when combining friction or bounciness i.e. the maximum of the two values is used. |
