---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.OnTriggerExit2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.OnTriggerExit2D.html"
source_sha256: 7f2073ed1fc151a7994c89fee395c72e6a262cd84407f99958324dcf69f67a59
---

# [Collider2D](Collider2D.md).OnTriggerExit2D(Collider2D)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other Collider2D involved in this collision. |

### Description

Sent when another object leaves a trigger collider attached to this object (2D physics only).

Further information about the other collider is reported in the Collider2D parameter passed during the call.  
  
Notes: Trigger events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Additional resources: [Collider2D](Collider2D.md) class, [OnTriggerEnter2D](Collider2D.OnTriggerEnter2D.md), [OnTriggerStay2D](Collider2D.OnTriggerStay2D.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    bool characterInQuicksand;

    void OnTriggerExit2D(Collider2D other)
    {
        characterInQuicksand = false;
    }
}
```
