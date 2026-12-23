---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.OnTriggerExit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.OnTriggerExit.html"
source_sha256: cd28194639fd5e17e88892fe8836100cfc843e4dc063d91adacd7b12810ac940
---

# [Collider](Collider.md).OnTriggerExit(Collider)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other Collider involved in this collision. |

### Description

OnTriggerExit is called when the [Collider](Collider.md) `other` has stopped touching the trigger.

This message is sent to the trigger and the Collider that touches the trigger.  
  
**Notes:** Trigger events are only sent if one of the Colliders also has a Rigidbody attached. Trigger events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.
[OnTriggerExit](Collider.OnTriggerExit.md) occurs on the FixedUpdate after the Colliders have stopped touching. The Colliders involved are not guaranteed to be at the point of initial separation. Deactivating or destroying a Collider while it is inside a trigger volume will not register an on exit event.  
  
Additional resources: [Collider.OnTriggerEnter](Collider.OnTriggerEnter.md) which contains a useful example.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnTriggerExit(Collider other)
    {
        // Destroy everything that leaves the trigger
        Destroy(other.gameObject);
    }
}
```
