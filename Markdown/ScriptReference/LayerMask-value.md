---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LayerMask-value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LayerMask-value.html"
source_sha256: 585f7d07cdcf338ee8aa349050dcf66ee7976c509e48b83163306298b8ee8bb4
---

# [LayerMask](LayerMask.md).value

## Declaration

```csharp
public int value;
```

### Description

Converts a layer mask value to an integer value.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Casts a ray using the layer mask,
    // which can be modified in the inspector.

    LayerMask mask = -1;
    void Update()
    {
        if (Physics.Raycast(transform.position, transform.forward, 100, mask.value))
        {
            Debug.Log("Hit something");
        }
    }
}
```
