---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Tan.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Tan.html"
source_sha256: 41f7d8049600852ab711aaffaee605baf9bcb903f447fcb2c3cb771d8f54b71d
---

# [Mathf](Mathf.md).Tan

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Tan(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | The input angle, in radians. |

### Returns

**float**
The return value in the range (-Infinity, Infinity).

### Description

Returns the tangent of angle `f` in radians.

The tangent trigonometric function has two properties than are worth considering:
- It has two vertical asymptotes at `f` = ±π/2. This means that when approaching these `f` values, the output of the function will grow towards ±Infinity (without ever reaching them).
- It is periodic at π intervals, which means that the output for a value `f` will be the same than the output for value `f` + π (or 2π, 3π, etc.)   
  
Additional resources: [Cos](Mathf.Cos.md), [Sin](Mathf.Sin.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        // Prints 2.287733E+07
        Debug.Log(Mathf.Tan(-Mathf.PI / 2.0f));
        // Prints 0
        Debug.Log(Mathf.Tan(0.0f));
        // Prints 2.287733E+07
        Debug.Log(Mathf.Tan(Mathf.PI / 2.0f));
        // Prints 1        
        Debug.Log(Mathf.Tan(Mathf.PI / 4.0f));
        // Prints 1
        Debug.Log(Mathf.Tan(Mathf.PI + Mathf.PI / 4.0f));
    }
}
```
