---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.OnCollisionExit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.OnCollisionExit.html"
source_sha256: 737c5853b90300a53c5db58e8c09b97e36d5d719457fa620ac918877ed18031a
---

# [Collider](Collider.md).OnCollisionExit(Collision)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The Collision data associated with this collision event. |

### Description

OnCollisionExit is called when this collider/rigidbody has stopped touching another rigidbody/collider.

In contrast to OnTriggerExit, OnCollisionExit is passed the [Collision](Collision.md) class and not a Collider.
The [Collision](Collision.md) class contains information about contact points, impact velocity etc.
If you don't use collisionInfo in the function, leave out the collisionInfo parameter as this avoids unneccessary calculations.
Notes: Collision events are only sent if one of the colliders also has a non-kinematic rigidbody attached. Collision events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnCollisionExit(Collision collisionInfo)
    {
        print("No longer in contact with " + collisionInfo.transform.name);
    }
}
```
