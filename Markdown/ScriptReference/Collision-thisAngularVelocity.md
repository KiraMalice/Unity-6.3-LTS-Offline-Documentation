---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-thisAngularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-thisAngularVelocity.html"
source_sha256: ff5a6c9e4dbbb35a8d95af2d75e665074e760a1b93ded6e1ce5f18abd84af6a5
---

# [Collision](Collision.md).thisAngularVelocity

## Declaration

```csharp
public Vector3 thisAngularVelocity;
```

### Description

The angular velocity of the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) belonging to the collider of the [Component](Component.md) that received the collision event (Read Only).

The angular velocity of the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) belonging to the collider of the [Component](Component.md) that received the collision event. The returned velocity is the one recorded at the moment of collision rather than the current one. If the collider doesn't have a rigid or articulation body attached, this returns [Vector3.zero](Vector3-zero.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnCollisionEnter(Collision collision)
    {
         // Print the angular velocity of our body during collision.
	 Debug.Log($"Collided with: {(collision.thisBody ?? collision.thisCollider).gameObject.name}, angular velocity at collision time: {collision.thisAngularVelocity}.");
    }
}
```
