---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnTriggerExit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnTriggerExit.html"
source_sha256: 27527bda3284f20c8a534a4e291a852774ffb64fd568b7e319a4f313a06cf10e
---

# [MonoBehaviour](MonoBehaviour.md).OnTriggerExit(Collider)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other collider involved in this collision. |

### Description

Called when a collider stops touching a trigger collider.

`OnTriggerExit` is called during whichever iteration of the physics `FixedUpdate` loop Unity detects that a collider is no longer touching a trigger it was previously touching.  
  
Both GameObjects must contain a [Collider](Collider.md) component. At least one of the colliders must be a trigger collider and at least one must be a physics body collider. For more information, refer to [OnTrigger events](../Manual/collider-interactions-ontrigger.md).  
  
Both the trigger and the collider that touches the trigger receive `OnTriggerExit` if they have implemented it. Trigger events are sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Deactivating or destroying either collider while they overlap doesn't cause an `OnTriggerExit` message to be sent. Physics backends report only that two shapes started or stopped overlapping, so Unity sends `OnTriggerExit` when the two colliders move apart. Deactivation and destruction don't produce an exit message, for two different reasons:

- If you deactivate a collider, or the GameObject it belongs to, the message would report a collider that is no longer in the simulation. Deactivating a GameObject also stops its scripts from receiving messages at all, unlike disabling a `MonoBehaviour`, which still receives trigger events.
- If you destroy a collider, there is nothing left to report to. The destroyed object can't receive the message, and the collider that `OnTriggerExit` supplies as its argument no longer exists.

Unity could send `OnTriggerExit` in these cases by storing and maintaining a record of every overlapping pair in the scene, but maintaining that record costs CPU time and memory in every project, including projects that don't need this behavior.  
  
Handle these cases in your own scripts instead: record the colliders that enter each trigger, then treat a recorded collider as having exited when [MonoBehaviour.OnDisable](MonoBehaviour.OnDisable.md) or [MonoBehaviour.OnDestroy](MonoBehaviour.OnDestroy.md) runs on it, or when it is no longer active. Record each collider's [EntityId](EntityId.md), and any data you need about it, while the collider is still alive. After Unity destroys a collider, the reference to it compares equal to `null`, so you can't read any values from it and you can't rely on it to report its own `EntityId`. For an example script, refer to [OnTrigger events](../Manual/collider-interactions-ontrigger.md).  
  
`OnTriggerExit` can be a coroutine.

```csharp
// Destroy everything that leaves the trigger

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnTriggerExit(Collider other)
    {
        Destroy(other.gameObject);
    }
}
```
