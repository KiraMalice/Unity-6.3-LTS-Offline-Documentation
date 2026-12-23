---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit-articulationBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit-articulationBody.html"
source_sha256: 424f31573ab40f21bb68a0a526140d3ca4c0b8492e1b788f495ab1210b0697d1
---

# [RaycastHit](RaycastHit.md).articulationBody

## Declaration

```csharp
public ArticulationBody articulationBody;
```

### Description

The [ArticulationBody](ArticulationBody.md) of the collider that was hit. If the collider is not attached to an articulation body then it is `null`.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class Example : MonoBehaviour
{
    // Apply a force to a clicked articulationBody object.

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
                if (hit.articulationBody != null)
                {
                    hit.articulationBody.AddForce(ray.direction * hitForce);
                }
            }
        }
    }
}
```

Additional resources: [Physics.Raycast](Physics.Raycast.md), [Physics.Linecast](Physics.Linecast.md), [Physics.RaycastAll](Physics.RaycastAll.md).
