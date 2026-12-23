---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnCollisionExit2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnCollisionExit2D.html"
source_sha256: 370647dff24f58eb0a4818bbe145c0304e00996ad221b67fa859fbc05b8f5025
---

# [MonoBehaviour](MonoBehaviour.md).OnCollisionExit2D(Collision2D)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The Collision2D data associated with this collision. |

### Description

Sent when a collider on another object stops touching this object's collider (2D physics only).

Further information about the objects involved is reported in the Collision2D parameter passed during the call. If you don't need this information then you can declare OnCollisionExit2D without the parameter.  
  
**Note:** Collision events will be sent to disabled MonoBehaviours, to allow enabling Behaviours in response to collisions.  
  
Additional resources: [Collision2D](Collision2D.md) class, [OnCollisionEnter2D](MonoBehaviour.OnCollisionEnter2D.md), [OnCollisionStay2D](MonoBehaviour.OnCollisionStay2D.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public bool characterInQuicksand;

    void OnCollisionExit2D(Collision2D other)
    {
        characterInQuicksand = false;
    }
}
```
