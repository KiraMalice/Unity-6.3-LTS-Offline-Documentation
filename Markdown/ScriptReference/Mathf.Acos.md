---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Acos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Acos.html"
source_sha256: 3a927e5823916fc9ef5ebc6c887089c7934ec4369d9d9a9b1cc4c4f989ec8225
---

# [Mathf](Mathf.md).Acos

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Acos(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Value to compute the arc-cosine for, in the range [-1,1]. |

### Returns

**float**
Angle in radians whose cosine equals `f`, in the range [0, Pi].

### Description

Returns the arc-cosine of `f` - the angle in radians whose cosine is `f`.

For values of `f` outside of the [-1,1] range, this function will return NaN.  
  
Additional resources: [Cos](Mathf.Cos.md).

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        // Prints NaN
        Debug.Log(Mathf.Acos(-1.0000001f));
        // Prints 3.141593
        Debug.Log(Mathf.Acos(-1));
        // Prints 1.570796
        Debug.Log(Mathf.Acos(0));
        // Prints 0
        Debug.Log(Mathf.Acos(1));
        // Prints NaN
        Debug.Log(Mathf.Acos(1.0000001f));
    }
}
```
