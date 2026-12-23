---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnCollisionStay2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnCollisionStay2D.html"
source_sha256: e75943b20768a183bb2e9946aafe3e205a8086a51e37769a2acaf33eb705c4a5
---

# [MonoBehaviour](MonoBehaviour.md).OnCollisionStay2D(Collision2D)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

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
  
Additional resources: [Collision2D](Collision2D.md) class, [OnCollisionEnter2D](MonoBehaviour.OnCollisionEnter2D.md), [OnCollisionExit2D](MonoBehaviour.OnCollisionExit2D.md).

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
