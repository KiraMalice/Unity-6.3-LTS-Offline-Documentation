---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.FloorToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.FloorToInt.html"
source_sha256: 4182a67dada20fa69121caa3c13c349a361b749a7db01dadf677bd5850459932
---

# [Mathf](Mathf.md).FloorToInt

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static int FloorToInt(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number to round down. |

### Returns

**int**
Greatest integer number smaller than `f`.

### Description

Returns the greatest integer number (cast as int) smaller than or equal to `f`.

When used with negative numbers, consider that values closer to 0 are considered greater than values closer to -Infinity.  
  
Additional resources: [Floor](Mathf.Floor.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Prints 10
        Debug.Log(Mathf.FloorToInt(10.0f));
        // Prints 10
        Debug.Log(Mathf.FloorToInt(10.2f));
        // Prints 10
        Debug.Log(Mathf.FloorToInt(10.7f));

        // Prints -10
        Debug.Log(Mathf.FloorToInt(-10.0f));
        // Prints -11
        Debug.Log(Mathf.FloorToInt(-10.2f));
        // Prints -11
        Debug.Log(Mathf.FloorToInt(-10.7f));
    }
}
```
