---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.OnCollisionStay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.OnCollisionStay.html"
source_sha256: 8662015252bffcf7f411cc0993d54fb6c696174afd6851ec8c1341062a06b8bf
---

# [Collider](Collider.md).OnCollisionStay(Collision)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The Collision data associated with this collision event. |

### Description

OnCollisionStay is called once per frame for every Collider or Rigidbody that touches another Collider or Rigidbody.

In contrast to OnTriggerStay, OnCollisionStay is passed the [Collision](Collision.md) class and not a Collider.
The [Collision](Collision.md) class contains information about contact points, impact velocity etc.
If you don't use collisionInfo in the function, leave out the collisionInfo parameter as this avoids unneccessary calculations.
Notes: Collision events are only sent if one of the colliders also has a non-kinematic rigidbody attached. Collision events are sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions. Collision stay events are not sent for sleeping Rigidbodies.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnCollisionStay(Collision collisionInfo)
    {
        // Debug-draw all contact points and normals
        foreach (ContactPoint contact in collisionInfo.contacts)
        {
            Debug.DrawRay(contact.point, contact.normal * 10, Color.white);
        }
    }
}
```
