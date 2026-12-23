---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Sqrt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Sqrt.html"
source_sha256: 936ae3fff42b34934b3420174e24ec891334c312b19c802b5a5403f11bb2bafe
---

# [Mathf](Mathf.md).Sqrt

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Sqrt(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number whose square root to calculate. |

### Returns

**float**
Real number whose square is `f`.

### Description

Returns square root of `f` (real number whose square equals `f`).

When used with negative values, the output will be equal to NaN.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // The formula made famous by Pythagoras, also used internally by
    // Vector3.Distance and several other standard functions.
    float HypotenuseLength(float sideALength, float sideBLength)
    {
        return Mathf.Sqrt(sideALength * sideALength + sideBLength * sideBLength);
    }
}
```
