---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LensFlare-color.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LensFlare-color.html"
source_sha256: 5148f1b7cfae756c52aee7f872b5fc36a4cfc6a104362fefb054470963bc5510
---

# [LensFlare](LensFlare.md).color

[Switch to Manual](../Manual/class-LensFlare.md "Go to LensFlare Component in the Manual")

## Declaration

```csharp
public Color color;
```

### Description

The color of the flare.

This controls the color of some flare elements (the ones that have *use light color* enabled).  
  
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
