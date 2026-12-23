---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D.html"
source_sha256: b60daa78742e86a1a7bb4fcb6e412f8d7d48ff48c6b47d80618a9c6ca0a71326
---

# Collision2D

class in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Collision details returned by 2D physics callback functions.

The collisions details are returned by [MonoBehaviour.OnCollisionEnter2D](MonoBehaviour.OnCollisionEnter2D.md), [MonoBehaviour.OnCollisionStay2D](MonoBehaviour.OnCollisionStay2D.md) and [MonoBehaviour.OnCollisionExit2D](MonoBehaviour.OnCollisionExit2D.md) callbacks. It details which [Collider2D](Collider2D.md) and [Rigidbody2D](Rigidbody2D.md) pairs are involved in the collision as well as contact points where the [Collider2D](Collider2D.md) meet. **Note:** During the `OnCollisionExit2D` event, there are no contacts to be retrieved.

### Properties

| Property | Description |
| --- | --- |
| [collider](Collision2D-collider.md) | The incoming Collider2D involved in the collision with the otherCollider. |
| [contactCount](Collision2D-contactCount.md) | Gets the number of contacts for this collision. |
| [contacts](Collision2D-contacts.md) | The specific points of contact with the incoming Collider2D. You should avoid using this as it produces memory garbage. Use GetContact or GetContacts instead. |
| [enabled](Collision2D-enabled.md) | Indicates whether the collision response or reaction is enabled or disabled. |
| [gameObject](Collision2D-gameObject.md) | The incoming GameObject involved in the collision. |
| [otherCollider](Collision2D-otherCollider.md) | The other Collider2D involved in the collision with the collider. |
| [otherRigidbody](Collision2D-otherRigidbody.md) | The other Rigidbody2D involved in the collision with the rigidbody. |
| [relativeVelocity](Collision2D-relativeVelocity.md) | The relative linear velocity of the two colliding objects (Read Only). |
| [rigidbody](Collision2D-rigidbody.md) | The incoming Rigidbody2D involved in the collision with the otherRigidbody. |
| [transform](Collision2D-transform.md) | The Transform of the incoming object involved in the collision. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetContact](Collision2D.GetContact.md) | Gets the contact point at the specified index. |
| [GetContacts](Collision2D.GetContacts.md) | Retrieves all contact points for contacts between collider and otherCollider. |
