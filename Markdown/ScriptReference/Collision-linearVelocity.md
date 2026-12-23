---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-linearVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-linearVelocity.html"
source_sha256: 15334cbe0c2804b1ae8f911a0ce0dec8b6b52db7eb9b61c93c2f51892035e1c5
---

# [Collision](Collision.md).linearVelocity

## Declaration

```csharp
public Vector3 linearVelocity;
```

### Description

The linear velocity of the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) belonging to the collider that your [Component](Component.md) collides with (Read Only).

The linear velocity of the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) belonging to the collider that your [Component](Component.md) collides with. The returned velocity is the one recorded at the moment of collision rather than the current one. If the collider doesn't have a rigid or articulation body attached, this returns [Vector3.zero](Vector3-zero.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnCollisionEnter(Collision collision)
    {
        // Print the linear velocity of the body we've collided with.
		Debug.Log($"Collided with: {(collision.body ?? collision.collider).gameObject.name}, linear velocity at collision time {collision.linearVelocity}.");
    }
}
```
