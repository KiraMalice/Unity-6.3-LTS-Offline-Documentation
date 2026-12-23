---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-cullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-cullingMask.html"
source_sha256: 431f233e282b3c01555c634e6256d6a6df2a4b82cdb210e7eca189d31c570058
---

# [ReflectionProbe](ReflectionProbe.md).cullingMask

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public int cullingMask;
```

### Description

This is used to render parts of the reflecion probe's surrounding selectively.

If the [GameObject](GameObject.md)'s `layerMask` AND the probe's `cullingMask` is zero then the game object will be invisible from this probe.
See [Layers](../Manual/Layers.md) for more information.

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var probe = GetComponent<ReflectionProbe>();
        // Only render objects in the first layer (Default layer) when capturing the probe's texture
        probe.cullingMask = 1 << 0;
    }
}
```

Additional resources: [Camera.cullingMask](Camera-cullingMask.md).
