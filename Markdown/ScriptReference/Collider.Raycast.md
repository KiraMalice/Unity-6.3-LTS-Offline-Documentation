---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.Raycast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.Raycast.html"
source_sha256: 01b124d6c0ebcfb05ae1d787cf7b4dda94b707ee6f08a7a4a58caf388d46c9fb
---

# [Collider](Collider.md).Raycast

## Declaration

```csharp
public bool Raycast(Ray ray,
out RaycastHit hitInfo,
float maxDistance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The starting point and direction of the ray. |
| hitInfo | If true is returned, `hitInfo` will contain more information about where the collider was hit. |
| maxDistance | The max length of the ray. |

### Returns

**bool**
True when the ray intersects the collider, otherwise false.

### Description

Casts a [Ray](Ray.md) that ignores all Colliders except this one.

Additional resources: [RaycastHit](RaycastHit.md).

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.InputSystem;
                        
public class ExampleClass : MonoBehaviour
{
    public Collider coll;

    void Start()
    {
        coll = GetComponent<Collider>();
    }

    void Update()
    {
        // Move this object to the position clicked by the mouse.
        if (Mouse.current.leftButton.wasPressedThisFrame)
        {
            Ray ray = Camera.main.ScreenPointToRay(Mouse.current.position.ReadValue());
            RaycastHit hit;

            if (coll.Raycast(ray, out hit, 100.0f))
            {
                transform.position = ray.GetPoint(100.0f);
            }
        }
    }
}
```
