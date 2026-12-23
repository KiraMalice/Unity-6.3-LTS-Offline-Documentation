---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.CeilToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.CeilToInt.html"
source_sha256: 502dc4cdbcaf1d33a42ec0076f3e02c53dc2a3c261715be95c6eadb712ea8059
---

# [Mathf](Mathf.md).CeilToInt

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static int CeilToInt(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number to round up. |

### Returns

**int**
Smallest integer number greater than `f`.

### Description

Returns the smallest integer number (cast as int) greater than or equal to `f`.

When used with negative numbers, consider that values closer to 0 are considered greater than values closer to -Infinity.  
  
Additional resources: [Ceil](Mathf.Ceil.md), [Floor](Mathf.Floor.md), [FloorToInt](Mathf.FloorToInt.md), [Round](Mathf.Round.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Prints 10
        Debug.Log(Mathf.CeilToInt(10.0f));
        // Prints 11
        Debug.Log(Mathf.CeilToInt(10.2f));
        // Prints 11
        Debug.Log(Mathf.CeilToInt(10.7f));

        // Prints -10
        Debug.Log(Mathf.CeilToInt(-10.0f));
        // Prints -10
        Debug.Log(Mathf.CeilToInt(-10.2f));
        // Prints -10
        Debug.Log(Mathf.CeilToInt(-10.7f));
    }
}
```
