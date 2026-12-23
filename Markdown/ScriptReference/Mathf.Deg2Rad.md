---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Deg2Rad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Deg2Rad.html"
source_sha256: 2b687d5daace4e5ff5cefc48667b2a14b00e103c85323b2fd98eaabc30529cba
---

# [Mathf](Mathf.md).Deg2Rad

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Deg2Rad;
```

### Description

Degrees-to-radians conversion constant (Read Only).

This is equal to *(PI \* 2) / 360*.  
  
Additional resources: [Rad2Deg](Mathf.Rad2Deg.md) constant.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float deg = 30.0F;

    void Start()
    {
        float rad = deg * Mathf.Deg2Rad;
        Debug.Log(deg + " degrees are equal to " + rad + " radians.");
    }
}
```
