---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Ceil.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Ceil.html"
source_sha256: 72b50468564424ce29c6cdd7f7de6334f55393250ce87c9d388d285ffa4d9bb0
---

# [Mathf](Mathf.md).Ceil

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Ceil(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number to round up. |

### Returns

**float**
Smallest integer number greater than `f`.

### Description

Returns the smallest integer number greater than or equal to `f`.

When used with negative numbers, consider that values closer to 0 are considered greater than values closer to -Infinity.  
  
Additional resources: [CeilToInt](Mathf.CeilToInt.md), [Floor](Mathf.Floor.md), [FloorToInt](Mathf.FloorToInt.md), [Round](Mathf.Round.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Prints 10.0f
        Debug.Log(Mathf.Ceil(10.0f));
        // Prints 11.0f
        Debug.Log(Mathf.Ceil(10.2f));
        // Prints 11.0f
        Debug.Log(Mathf.Ceil(10.7f));

        // Prints -10.0f
        Debug.Log(Mathf.Ceil(-10.0f));
        // Prints -10.0f
        Debug.Log(Mathf.Ceil(-10.2f));
        // Prints -10.0f
        Debug.Log(Mathf.Ceil(-10.7f));
    }
}
```
