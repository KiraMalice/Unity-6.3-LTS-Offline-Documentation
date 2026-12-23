---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.OnCollisionEnter2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.OnCollisionEnter2D.html"
source_sha256: 2c1e91c139d044993b21c62539d40eefea9b57819478d6e11a66987094e4f952
---

# [Collider2D](Collider2D.md).OnCollisionEnter2D(Collision2D)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The Collision2D data associated with this collision. |

### Description

Sent when an incoming collider makes contact with this object's collider (2D physics only).

Further information about the collision is reported in the Collision 2D parameter passed during the call.  
  
Notes: Collision events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Additional resources: [Collision2D](Collision2D.md) class, [OnCollisionExit2D](Collider2D.OnCollisionExit2D.md), [OnCollisionStay2D](Collider2D.OnCollisionStay2D.md).

```csharp
using UnityEngine; 
public class Example : MonoBehaviour 
{ 
    void OnCollisionEnter2D(Collision2D collision) 
    { 
        if (collision.gameObject.CompareTag("Enemy")) 
        { 
            collision.gameObject.SendMessage("ApplyDamage", 10); 
        } 
    } 
}
```
