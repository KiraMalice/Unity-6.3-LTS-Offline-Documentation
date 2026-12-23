---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-controller.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-controller.html"
source_sha256: d6fbbb0f121b12bf091932cb320a64181d66bb61706c470aa75f89a3d8e036d8
---

# [ControllerColliderHit](ControllerColliderHit.md).controller

## Declaration

```csharp
public characterController controller;
```

### Description

The controller that hit the collider.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    //Disable collision detection on CharacterControllers we touch.
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        hit.controller.detectCollisions = false;
    }
}
```
