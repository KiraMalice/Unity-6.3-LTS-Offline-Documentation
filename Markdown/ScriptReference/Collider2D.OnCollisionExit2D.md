---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.OnCollisionExit2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.OnCollisionExit2D.html"
source_sha256: d32468366dba7ad0313d098ae8b8243ce5e2ed7a92488e653e47741d7714eabf
---

# [Collider2D](Collider2D.md).OnCollisionExit2D(Collision2D)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The Collision2D data associated with this collision. |

### Description

Sent when a collider on another object stops touching this object's collider (2D physics only).

Further information about the objects involved is reported in the Collision2D parameter passed during the call.  
  
Notes: Collision events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Additional resources: [Collision2D](Collision2D.md) class, [OnCollisionEnter2D](Collider2D.OnCollisionEnter2D.md), [OnCollisionStay2D](Collider2D.OnCollisionStay2D.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    int bumpCount;
    void OnCollisionExit2D(Collision2D collision)
    {
        if (collision.gameObject.tag == "DodgemCar")
        {
            bumpCount++;
        }
    }
}
```
