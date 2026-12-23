---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.OnCollisionStay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.OnCollisionStay.html"
source_sha256: a9d556a898f4323318a6a027137ff5e09382cdb3b3c4d35d3de00a9390b3fa22
---

# [Rigidbody](Rigidbody.md).OnCollisionStay(Collision)

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp

```

### Description

OnCollisionStay is called once per frame for every Collider or Rigidbody that touches another Collider or Rigidbody.

In contrast to OnTriggerStay, OnCollisionStay is passed the [Collision](Collision.md) class and not a Collider.
The [Collision](Collision.md) class contains information about contact points, impact velocity etc.
If you don't use collisionInfo in the function, leave out the collisionInfo parameter as this avoids unneccessary calculations.
Notes: Collision events are only sent if one of the colliders also has a non-kinematic rigidbody attached. Collision events are sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions. Collision stay events are not sent for sleeping Rigidbodies.

```csharp
// Debug-draw all contact points and normals

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnCollisionStay(Collision collisionInfo)
    {
        foreach (ContactPoint contact in collisionInfo.contacts)
        {
            Debug.DrawRay(contact.point, contact.normal, Color.white);
        }
    }
}
```
