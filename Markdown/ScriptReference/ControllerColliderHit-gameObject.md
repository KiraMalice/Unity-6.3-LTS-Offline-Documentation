---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-gameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-gameObject.html"
source_sha256: e56be237ec8ac567fcdc3434859b1310e1f0cb6c71c123aa5baa11b801f672b2
---

# [ControllerColliderHit](ControllerColliderHit.md).gameObject

## Declaration

```csharp
public GameObject gameObject;
```

### Description

The game object that was hit by the controller.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        // Objects we touch, move them to position (0, 0, 0)
        hit.gameObject.transform.position = Vector3.zero;
    }
}
```
