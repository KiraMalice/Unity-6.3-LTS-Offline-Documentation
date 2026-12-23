---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderingLayerMask-operator_uint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderingLayerMask-operator_uint.html"
source_sha256: 52d7ca5268a73d787bd075cad9920a962ee11d72e36ac31f86fabc5b27646c1c
---

# [RenderingLayerMask](RenderingLayerMask.md).RenderingLayerMask

## Declaration

```csharp

```

### Description

Implicitly converts `uint` to a RenderingLayerMask.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Converts a uint to a rendering layer and prints all the rendering layer names.
        // As the value is 1025, it will print "Default" and Rendering Layer 10 Name.
        // 2^0 + 2^10 = 1 + 1024 = 1025

        uint number = 1025;
        RenderingLayerMask mask = number;
        for (int i = 0; i < 32; i++)
        {
            if ((mask.value & (1 << i)) != 0)
            {
                Debug.Log($"Rendering Layer {i}: {RenderingLayerMask.RenderingLayerToName(i)}");
            }
        }
    }
}
```
