---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.RoundToInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.RoundToInt.html"
source_sha256: e41516214e0aef023415dd2a1e2a9136ffb5253a241eb61f5a9b2a1747c3af51
---

# [Mathf](Mathf.md).RoundToInt

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static int RoundToInt(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number to round. |

### Returns

**int**
Nearest integer number to `f`.

### Description

Returns `f` rounded to the nearest integer number (cast as int).

If the number ends in .5 so it is halfway between two integers, one of which is even and the other odd, the even number is returned.  
  
Additional resources: [Round](Mathf.Round.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // Prints 10
        Debug.Log(Mathf.RoundToInt(10.0f));
        // Prints 10
        Debug.Log(Mathf.RoundToInt(10.2f));
        // Prints 11
        Debug.Log(Mathf.RoundToInt(10.7f));
        // Prints 10
        Debug.Log(Mathf.RoundToInt(10.5f));
        // Prints 12
        Debug.Log(Mathf.RoundToInt(11.5f));

        // Prints -10
        Debug.Log(Mathf.RoundToInt(-10.0f));
        // Prints -10
        Debug.Log(Mathf.RoundToInt(-10.2f));
        // Prints -11
        Debug.Log(Mathf.RoundToInt(-10.7f));
        // Prints -10
        Debug.Log(Mathf.RoundToInt(-10.5f));
        // Prints -12
        Debug.Log(Mathf.RoundToInt(-11.5f));
    }
}
```
