---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-transform.html"
source_sha256: 5bfd9bff5ff97edaf946001882b58c76c18ff8f964deda38b3248949f0f960bd
---

# [ControllerColliderHit](ControllerColliderHit.md).transform

## Declaration

```csharp
public Transform transform;
```

### Description

The transform that was hit by the controller.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Print the transform's name that collided with this ControllerCollider
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        if (hit != null)
        {
            Debug.Log("I'm colliding with: " + hit.transform.name);
        }
    }
}
```
