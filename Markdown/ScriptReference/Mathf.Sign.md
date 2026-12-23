---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Sign.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Sign.html"
source_sha256: 75a09f51bb1dd9e6e5b1524615fafcc227e139ad08c8f89347f1094a0a4a611f
---

# [Mathf](Mathf.md).Sign

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Sign(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number whose sign will be retrieved. |

### Returns

**float**
Mathematical sign of `f`.

### Description

Returns the mathematical sign of `f`.

Returns either a value of -1 when `f` is negative, or a value of 1 when `f` is 0 or greater. This is different from standard 'Sign' implementations which return 0 whenever `f` equals 0.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints -1
        Debug.Log(Mathf.Sign(-10));
        // Prints 1
        Debug.Log(Mathf.Sign(0));
        // Prints 1
        Debug.Log(Mathf.Sign(10));
    }
}
```
