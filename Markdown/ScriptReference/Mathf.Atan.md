---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Atan.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Atan.html"
source_sha256: c885996784ddd46080e52c7b9ce90a6eafef83b516a1369a920f7525afe8c471
---

# [Mathf](Mathf.md).Atan

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Atan(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Value to compute the arc-tangent for, in the range [-Infinity, Infinity]. |

### Returns

**float**
Angle in radians whose tangent equals `f`, in the range [-Pi/2, Pi/2].

### Description

Returns the arc-tangent of `f` - the angle in radians whose tangent is `f`.

For values of `f` outside of the [-1,1] range, this function will return NaN.  
  
Additional resources: [Tan](Mathf.Tan.md), [Atan2](Mathf.Atan2.md).

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        // Prints -1.570796
        Debug.Log(Mathf.Atan(-Mathf.Infinity));
        // Prints -0.7853982
        Debug.Log(Mathf.Atan(-1));
        // Prints 0
        Debug.Log(Mathf.Atan(0));
        // Prints 0.7853982
        Debug.Log(Mathf.Atan(1));
        // Prints 1.570796
        Debug.Log(Mathf.Atan(Mathf.Infinity));
    }
}
```
