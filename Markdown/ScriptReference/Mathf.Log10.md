---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Log10.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Log10.html"
source_sha256: a437b67dd39a6a8bfd5020471bf03b7199bca7b9cbdbd5ae5152ea1d248ddcfb
---

# [Mathf](Mathf.md).Log10

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Log10(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Value to compute the logarithm for. |

### Returns

**float**
Result of the logarithm operation.

### Description

Returns the base 10 logarithm of a specified number.

Computing the base-10 logarithm of `f` is the inverse operation to raising 10 to the power of the output of this function. This means that 'Mathf.Pow(10, x) = f', with x being the output of this function.  
  
Additional resources: [Pow](Mathf.Pow.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // logarithm of 100 in base 10
        // Prints 2
        print(Mathf.Log10(100));
    }
}
```
