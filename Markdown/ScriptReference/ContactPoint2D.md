---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint2D.html"
source_sha256: 97302ddbb41fd2a08d4a106a13a32d0a6b03d7376c8756a7e7c662f8a6136a3c
---

# ContactPoint2D

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Details about a specific point of contact involved in a 2D physics collision.

A contact point describes a point of intersection between two [Collider2D](Collider2D.md). [ContactPoint2D](ContactPoint2D.md) can only exist on [Collider2D](Collider2D.md) that are not set to be triggers as triggers do not define contact points.  
  
Additional resources: [Collider2D.isTrigger](Collider2D-isTrigger.md), [Physics2D.GetContacts](Physics2D.GetContacts.md), [Rigidbody2D.GetContacts](Rigidbody2D.GetContacts.md), [Collider2D.GetContacts](Collider2D.GetContacts.md) and [Collision2D](Collision2D.md).

### Properties

| Property | Description |
| --- | --- |
| [bounciness](ContactPoint2D-bounciness.md) | The effective bounciness used for the ContactPoint2D. |
| [collider](ContactPoint2D-collider.md) | The incoming Collider2D involved in the collision with the otherCollider. |
| [enabled](ContactPoint2D-enabled.md) | Indicates whether the collision response or reaction is enabled or disabled. |
| [friction](ContactPoint2D-friction.md) | The effective friction used for the ContactPoint2D. |
| [normal](ContactPoint2D-normal.md) | Surface normal at the contact point. |
| [normalImpulse](ContactPoint2D-normalImpulse.md) | Gets the impulse applied at the contact point along the ContactPoint2D.normal. |
| [otherCollider](ContactPoint2D-otherCollider.md) | The other Collider2D involved in the collision with the collider. |
| [otherRigidbody](ContactPoint2D-otherRigidbody.md) | The other Rigidbody2D involved in the collision with the rigidbody. |
| [point](ContactPoint2D-point.md) | The point of contact between the two colliders in world space. |
| [relativeVelocity](ContactPoint2D-relativeVelocity.md) | Gets the relative velocity of the two colliders at the contact point (Read Only). |
| [rigidbody](ContactPoint2D-rigidbody.md) | The incoming Rigidbody2D involved in the collision with the otherRigidbody. |
| [separation](ContactPoint2D-separation.md) | Gets the distance between the colliders at the contact point. |
| [tangentImpulse](ContactPoint2D-tangentImpulse.md) | Gets the impulse applied at the contact point which is perpendicular to the ContactPoint2D.normal. |
