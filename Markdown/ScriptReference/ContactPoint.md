---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint.html"
source_sha256: d8754c3b9d7f2cb2b6ec21f01139301d2a00272a17d7cec6a0f6a52b847687a4
---

# ContactPoint

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

Describes a contact point where the collision occurs.

Contact points are stored in [Collision](Collision.md) structure.  
  
Additional resources: [Collision](Collision.md), [Collider.OnCollisionEnter](Collider.OnCollisionEnter.md), [Collider.OnCollisionStay](Collider.OnCollisionStay.md), [Collider.OnCollisionExit](Collider.OnCollisionExit.md).

### Properties

| Property | Description |
| --- | --- |
| [impulse](ContactPoint-impulse.md) | The impulse applied to this contact pair to resolve the collision. |
| [normal](ContactPoint-normal.md) | Normal of the contact point. |
| [otherCollider](ContactPoint-otherCollider.md) | The other collider in contact at the point. |
| [point](ContactPoint-point.md) | The point of contact. |
| [separation](ContactPoint-separation.md) | The distance between the colliders at the contact point. |
| [thisCollider](ContactPoint-thisCollider.md) | The first collider in contact at the point. |
