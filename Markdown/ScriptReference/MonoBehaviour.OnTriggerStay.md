---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnTriggerStay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnTriggerStay.html"
source_sha256: 632065d33e303c59a85dcb083edb240c8d66a04a88876f55ed8c27809a843642
---

# [MonoBehaviour](MonoBehaviour.md).OnTriggerStay(Collider)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other Collider involved in this collision. |

### Description

Called once per physics update for every collider that is touching the trigger.

`OnTriggerStay` is called on every physics update while a collider remains touching the trigger.  
  
Both GameObjects must contain a [Collider](Collider.md) component. At least one of the colliders must be a trigger collider and at least one must be a physics body collider. For more information, refer to [OnTrigger events](../Manual/collider-interactions-ontrigger.md).  
  
Both the trigger and the collider that touches the trigger receive `OnTriggerEnter` if they have implemented it. Trigger events are sent to disabled MonoBehaviours to allow enabling Behaviours in response to collisions.

```csharp
// Applies an upwards force to all rigidbodies that enter the trigger.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnTriggerStay(Collider other)
    {
        if (other.attachedRigidbody)
        {
            other.attachedRigidbody.AddForce(Vector3.up * 10);
        }
    }
}
```

OnTriggerStay can be a co-routine, simply use the yield statement in the function.
