---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-rigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-rigidbody.html"
source_sha256: 791382287e662ced35d1c0e0b6a65ab11ab0f12a99396af021caa3731382b914
---

# [ControllerColliderHit](ControllerColliderHit.md).rigidbody

## Declaration

```csharp
public Rigidbody rigidbody;
```

### Description

The rigidbody that was hit by the controller.

Null if we didn't touch a rigidbody but a static collider.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Activate the gravity of other object we touch
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        if (hit != null)
        {
            hit.rigidbody.useGravity = true;
        }
    }
}
```
