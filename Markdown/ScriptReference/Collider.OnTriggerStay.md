---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.OnTriggerStay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.OnTriggerStay.html"
source_sha256: dc64c02a4ea35fccdb431fb531791d3b9830de34a6bd5c20f52c4e214613c31f
---

# [Collider](Collider.md).OnTriggerStay(Collider)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other Collider involved in this collision. |

### Description

OnTriggerStay is called *almost* all the frames for every [Collider](Collider.md) **other** that is touching the trigger. The function is on the physics timer so it won't necessarily run every frame.

This message is sent to the trigger and the collider that touches the trigger.
Note that trigger events are only sent if one of the colliders also has a rigidbody attached. Trigger events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Additional resources: [Collider.OnTriggerEnter](Collider.OnTriggerEnter.md) which contains a useful example.

```csharp
using UnityEngine;
using System.Collections;
public class ExampleClass : MonoBehaviour
{
    // Applies an upwards force to all rigidbodies that enter the trigger.
    void OnTriggerStay(Collider other)
    {
        if (other.attachedRigidbody)
            other.attachedRigidbody.AddForce(Vector3.up * 10);
    }
}
```
