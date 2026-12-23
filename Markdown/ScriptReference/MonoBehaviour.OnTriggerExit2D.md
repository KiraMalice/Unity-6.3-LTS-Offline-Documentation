---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnTriggerExit2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnTriggerExit2D.html"
source_sha256: f19e3da3a54acac56a65c7528f30bc31c2d3b3220531c7f4962ebd495e6feacd
---

# [MonoBehaviour](MonoBehaviour.md).OnTriggerExit2D(Collider2D)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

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
  
**Note:** Trigger events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Additional resources: [Collider2D](Collider2D.md) class, [OnTriggerEnter2D](MonoBehaviour.OnTriggerEnter2D.md), [OnTriggerStay2D](MonoBehaviour.OnTriggerStay2D.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public bool characterInQuicksand;

    void OnTriggerExit2D(Collider2D other)
    {
        characterInQuicksand = false;
    }
}
```
