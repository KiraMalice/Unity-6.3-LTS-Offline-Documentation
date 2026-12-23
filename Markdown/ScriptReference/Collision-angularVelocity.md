---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-angularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-angularVelocity.html"
source_sha256: 37755b3d2a8e0d22fb660b5cc4318a2d8995555ac8d6e44d84202ed884700fd7
---

# [Collision](Collision.md).angularVelocity

## Declaration

```csharp
public Vector3 angularVelocity;
```

### Description

The angular velocity of the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) that belong to the collider that your [Component](Component.md) collides with (Read Only).

The angular velocity of the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) that belong to the collider that your [Component](Component.md) collides with. The returned velocity is the one recorded at the moment of collision rather than the current velocity. If the collider doesn't have a [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) attached, this returns [Vector3.zero](Vector3-zero.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnCollisionEnter(Collision collision)
    {
        // Print the angular velocity of the body we've collided with.
		Debug.Log($"Collided with: {(collision.body ?? collision.collider).gameObject.name}, angular velocity at collision time {collision.angularVelocity}.");
    }
}
```
