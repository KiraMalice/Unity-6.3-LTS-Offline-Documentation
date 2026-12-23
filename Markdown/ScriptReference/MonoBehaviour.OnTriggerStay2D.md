---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnTriggerStay2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnTriggerStay2D.html"
source_sha256: f3a4e82880038bd45ed4f68b114c13707df5c823e756ce0f8b6a08ee43e8abad
---

# [MonoBehaviour](MonoBehaviour.md).OnTriggerStay2D(Collider2D)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other Collider2D involved in this collision. |

### Description

Sent once per physics update when another object is within a trigger collider attached to this object (2D physics only).

Further information about the other collider is reported in the Collider2D parameter passed during the call.  
  
**Note:** Trigger events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Additional resources: [Collider2D](Collider2D.md) class, [OnTriggerEnter2D](MonoBehaviour.OnTriggerEnter2D.md), [OnTriggerExit2D](MonoBehaviour.OnTriggerExit2D.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnTriggerStay2D(Collider2D other)
    {
        other.attachedRigidbody.AddForce(-0.1F * other.attachedRigidbody.linearVelocity);
    }
}
```
