---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Exp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Exp.html"
source_sha256: 1d6267dd6cad38f21e1225d6e95dbd01e8f420ac5d988a7330088084b4e8ea8b
---

# [Mathf](Mathf.md).Exp

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Exp(float power);
```

### Parameters

| Parameter | Description |
| --- | --- |
| power | Exponent of the exponentiation operation. |

### Returns

**float**
Result of the exponentiation operation.

### Description

Returns the result of raising euler's number (e) to the power `power`.

The result of this function is the same as the result of 'Mathf.Pow(e, power)', with e being Euler's number (2.718282).  
  
Additional resources: [Pow](Mathf.Pow.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints Infinity
        Debug.Log(Mathf.Exp(Mathf.Infinity));
        // Prints 2.718282
        Debug.Log(Mathf.Exp(1));
        // Prints 1
        Debug.Log(Mathf.Exp(0));
        // Prints 0
        Debug.Log(Mathf.Exp(-Mathf.Infinity));
    }
}
```
