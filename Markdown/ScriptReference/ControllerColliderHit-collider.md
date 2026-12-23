---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-collider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-collider.html"
source_sha256: d07bff0d09c44461558f3d872d3bb83c6acb241aca59c30f5991b2ba98176858
---

# [ControllerColliderHit](ControllerColliderHit.md).collider

## Declaration

```csharp
public Collider collider;
```

### Description

The collider that was hit by the controller.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        // Call a damage function on the object we hit.
        hit.gameObject.SendMessage("ApplyDamage", 5);
    }
}
```
