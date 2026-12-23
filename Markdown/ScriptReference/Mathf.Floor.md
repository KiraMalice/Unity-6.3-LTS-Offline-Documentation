---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Floor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Floor.html"
source_sha256: 6eafba21e4ee28743d4ca955c32b36b1b6f20399fd855eb479750a59506afe90
---

# [Mathf](Mathf.md).Floor

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Floor(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number to round down. |

### Returns

**float**
Greatest integer number smaller than `f`.

### Description

Returns the greatest integer number smaller than or equal to `f`.

When used with negative numbers, consider that values closer to 0 are considered greater than values closer to -Infinity.  
  
Additional resources: [FloorToInt](Mathf.FloorToInt.md), [Ceil](Mathf.Ceil.md), [Round](Mathf.Round.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Prints 10.0f
        Debug.Log(Mathf.Floor(10.0f));
        // Prints 10.0f
        Debug.Log(Mathf.Floor(10.2f));
        // Prints 10.0f
        Debug.Log(Mathf.Floor(10.7f));

        // Prints -10.0f
        Debug.Log(Mathf.Floor(-10.0f));
        // Prints -11.0f
        Debug.Log(Mathf.Floor(-10.2f));
        // Prints -11.0f
        Debug.Log(Mathf.Floor(-10.7f));
    }
}
```
