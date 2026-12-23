---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision-thisLinearVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision-thisLinearVelocity.html"
source_sha256: c43e05a987116dd4407bfd277507143083a57c2f7cbdbbc09d805cfa54cbd307
---

# [Collision](Collision.md).thisLinearVelocity

## Declaration

```csharp
public Vector3 thisLinearVelocity;
```

### Description

The linear velocity of the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) belonging to the collider of the [Component](Component.md) that received the [Collision](Collision.md) event (Read Only).

The linear velocity of the [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) belonging to the collider of the [Component](Component.md) that received the [Collision](Collision.md) event. The returned velocity is the one recorded at the moment of collision rather than the current one. If the collider doesn't have a rigid or articulation body attached, this returns [Vector3.zero](Vector3-zero.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnCollisionEnter(Collision collision)
    {
         // Print the linear velocity of our body during collision.
	 Debug.Log($"Collided with: {(collision.thisBody ?? collision.thisCollider).gameObject.name}, linear velocity at collision time: {collision.thisLinearVelocity}.");
    }
}
```
