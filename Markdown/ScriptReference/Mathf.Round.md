---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Round.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Round.html"
source_sha256: 6895883b61c2ba820bf40f3655f1d675a06edf3c89025fe99e87026c65ee8897
---

# [Mathf](Mathf.md).Round

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Round(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number to round. |

### Returns

**float**
Nearest integer number to `f`.

### Description

Returns `f` rounded to the nearest integer number.

If the number ends in .5 so it is halfway between two integers, one of which is even and the other odd, the even number is returned.  
  
Additional resources: [RoundToInt](Mathf.RoundToInt.md), [Ceil](Mathf.Ceil.md), [Floor](Mathf.Floor.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Use this for initialization
    void Start()
    {
        // Prints 10
        Debug.Log(Mathf.Round(10.0f));

        // Prints 10
        Debug.Log(Mathf.Round(10.2f));

        // Prints 11
        Debug.Log(Mathf.Round(10.7f));

        // Prints 10
        Debug.Log(Mathf.Round(10.5f));

        // Prints 12
        Debug.Log(Mathf.Round(11.5f));

        // Prints -10
        Debug.Log(Mathf.Round(-10.0f));

        // Prints -10
        Debug.Log(Mathf.Round(-10.2f));

        // Prints -11
        Debug.Log(Mathf.Round(-10.7f));

        // Prints -10
        Debug.Log(Mathf.Round(-10.5f));

        // Prints -12
        Debug.Log(Mathf.Round(-11.5f));
    }
}
```
