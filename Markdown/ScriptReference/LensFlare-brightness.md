---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LensFlare-brightness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LensFlare-brightness.html"
source_sha256: 0826c324b4d3478e51fbd37626b21014a0a6b241484b0c2b3fc164cb145fe9c7
---

# [LensFlare](LensFlare.md).brightness

[Switch to Manual](../Manual/class-LensFlare.md "Go to LensFlare Component in the Manual")

## Declaration

```csharp
public float brightness;
```

### Description

The strength of the flare.

This controls the size and brightness of the flare elements.  
  
Additional resources: [Lens flare component](../Manual/class-LensFlare.md), [flare assets](../Manual/class-Flare.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Increments the strenght of the Lensflare lf when the Transform tr
    // gets closer to the Lens flare

    public LensFlare lf;
    public Transform tr;

    void Update()
    {
        lf.brightness = 1 / Vector3.Distance(lf.transform.position, tr.position);
    }
}
```
