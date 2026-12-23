---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.OnCollisionStay2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.OnCollisionStay2D.html"
source_sha256: 03fc86e5daa0a6d044302daf0dd0dd7a1668c29276930f1055258d263d493bd4
---

# [Collider2D](Collider2D.md).OnCollisionStay2D(Collision2D)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The Collision2D data associated with this collision. |

### Description

Sent each frame where a collider on another object is touching this object's collider (2D physics only).

Further information about the objects involved is reported in the Collision2D parameter passed during the call. If you don't need this information then you can declare OnCollisionStay2D without the parameter.  
  
**Note:** Collision events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions. Collision stay events are not sent for sleeping Rigidbodies.  
  
Additional resources: [Collision2D](Collision2D.md) class, [OnCollisionEnter2D](Collider2D.OnCollisionEnter2D.md), [OnCollisionExit2D](Collider2D.OnCollisionExit2D.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    float rechargeRate = 10.0f;
    float batteryLevel;

    void OnCollisionStay2D(Collision2D collision)
    {
        if (collision.gameObject.tag == "RechargePoint")
        {
            batteryLevel = Mathf.Min(batteryLevel + rechargeRate * Time.deltaTime, 100.0f);
        }
    }
}
```
