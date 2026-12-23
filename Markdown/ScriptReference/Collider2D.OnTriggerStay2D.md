---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.OnTriggerStay2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.OnTriggerStay2D.html"
source_sha256: 7fad8903ad535690816c32cff98c505e5286983a4d1a7b705cf3ff8f972c07de
---

# [Collider2D](Collider2D.md).OnTriggerStay2D(Collider2D)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other Collider2D involved in this collision. |

### Description

Sent each frame where another object is within a trigger collider attached to this object (2D physics only).

Further information about the other collider is reported in the Collider2D parameter passed during the call.  
  
Notes: Trigger events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Additional resources: [Collider2D](Collider2D.md) class, [OnTriggerEnter2D](Collider2D.OnTriggerEnter2D.md), [OnTriggerExit2D](Collider2D.OnTriggerExit2D.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    bool characterInQuicksand = false;

    void OnTriggerStay2D(Collider2D collider)
    {
        collider.attachedRigidbody.AddForce(-0.1f * collider.attachedRigidbody.linearVelocity);
    }
}
```
