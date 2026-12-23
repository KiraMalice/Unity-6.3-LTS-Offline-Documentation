---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Asin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Asin.html"
source_sha256: 94c5fb9a29de6708378cba51f344cd731f947183d78f98ca03f00d3aaf58973b
---

# [Mathf](Mathf.md).Asin

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Asin(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Value to compute the arc-sine for, in the range [-1,1]. |

### Returns

**float**
Angle in radians whose sine equals `f`, in the range [-Pi/2, Pi/2].

### Description

Returns the arc-sine of `f` - the angle in radians whose sine is `f`.

For values of `f` outside of the [-1,1] range, this function will return NaN.  
  
Additional resources: [Sin](Mathf.Sin.md).

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        // Prints NaN
        Debug.Log(Mathf.Asin(-1.0000001f));
        // Prints -1.570796
        Debug.Log(Mathf.Asin(-1));
        // Prints 0
        Debug.Log(Mathf.Asin(0));
        // Prints 1.570796
        Debug.Log(Mathf.Asin(1));
        // Prints NaN
        Debug.Log(Mathf.Asin(1.0000001f));
    }
}
```
