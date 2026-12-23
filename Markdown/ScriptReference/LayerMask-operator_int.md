---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LayerMask-operator_int.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LayerMask-operator_int.html"
source_sha256: 9fc37890be8cb75e7dce217390ab40eb49a3047451cc40eb297fea588536a8f2
---

# [LayerMask](LayerMask.md).LayerMask

## Declaration

```csharp

```

### Description

Implicitly converts an integer to a LayerMask.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Converts an int to a layer mask and prints all the layer names.
        // As the value is 3, it will print "Default" and "TransparentFX".
        // 2^0 + 2^1 = 1 + 2 = 3

        int number = 3;
        LayerMask layerMask;
        
        // ✅ This line is the key to this example:
        // Implicitly converts the integer 'number' into a LayerMask.
        // This uses LayerMask.LayerMask implicitly.
        layerMask = number;
        for (int i = 0; i < 32; i++)
        {
            if ((layerMask.value & (1 << i)) != 0)
            {
                Debug.Log($"Layer {i}: {LayerMask.LayerToName(i)}");
            }
        }
    }
}
```
