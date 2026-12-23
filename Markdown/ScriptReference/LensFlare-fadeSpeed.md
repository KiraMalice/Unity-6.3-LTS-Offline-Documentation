---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LensFlare-fadeSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LensFlare-fadeSpeed.html"
source_sha256: 1a4d4541ed7804797175e3b61e7e3b332386c7f829736a8b1628d7b8c470078a
---

# [LensFlare](LensFlare.md).fadeSpeed

[Switch to Manual](../Manual/class-LensFlare.md "Go to LensFlare Component in the Manual")

## Declaration

```csharp
public float fadeSpeed;
```

### Description

The fade speed of the flare.

Additional resources: [Lens flare component](../Manual/class-LensFlare.md), [flare assets](../Manual/class-Flare.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Increments the strenght of the Lensflare lf when the Transform tr
    // gets closer to the Lens flare

    public LensFlare lf;
    public Transform tr;

    void Start()
    {
        lf.fadeSpeed = 0.5f;
    }
}
```
