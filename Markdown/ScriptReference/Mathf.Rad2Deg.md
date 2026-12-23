---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Rad2Deg.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Rad2Deg.html"
source_sha256: 36947f3093a596df098e4bfd1329076f50386eb23e87a5181f3c346feed450a2
---

# [Mathf](Mathf.md).Rad2Deg

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Rad2Deg;
```

### Description

Radians-to-degrees conversion constant (Read Only).

This is equal to *360 / (PI \* 2)*.  
  
Additional resources: [Deg2Rad](Mathf.Deg2Rad.md) constant.

```csharp
using UnityEngine;

public class MathfRad2Deg : MonoBehaviour
{
    // convert 1 radian to degrees

    float rad = 1.0f;

    void Start()
    {
        float deg = rad * Mathf.Rad2Deg;
        //This will output 1 radians are equal to 57.29578 degrees
        Debug.Log(rad + " radians are equal to " + deg + " degrees.");
    }
}
```
