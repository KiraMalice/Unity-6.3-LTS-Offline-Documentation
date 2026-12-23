---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit-rigidbody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit-rigidbody.html"
source_sha256: 3235dad53363a536a5dce2a616999a8578877e1431903fb53eb50e6a87fd862d
---

# [RaycastHit](RaycastHit.md).rigidbody

## Declaration

```csharp
public Rigidbody rigidbody;
```

### Description

The [Rigidbody](Rigidbody.md) of the collider that was hit. If the collider is not attached to a rigidbody then it is `null`.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class Example : MonoBehaviour
{
    // Apply a force to a clicked rigidbody object.

    // The force applied to an object when hit.
    float hitForce;

    void Update()
    {
        if (Mouse.current.leftButton.wasPressedThisFrame)
        {
            RaycastHit hit;
            Ray ray = Camera.main.ScreenPointToRay(Mouse.current.position.ReadValue());

            if (Physics.Raycast(ray, out hit))
            {
                if (hit.rigidbody != null)
                {
                    hit.rigidbody.AddForce(ray.direction * hitForce);
                }
            }
        }
    }
}
```

Additional resources: [Physics.Raycast](Physics.Raycast.md), [Physics.Linecast](Physics.Linecast.md), [Physics.RaycastAll](Physics.RaycastAll.md).
