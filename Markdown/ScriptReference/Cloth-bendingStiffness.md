---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-bendingStiffness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-bendingStiffness.html"
source_sha256: 8f0848cbaf74cc24e18b49b7de67f65534ecceee1e31e4399e9f35140bc3b2d8
---

# [Cloth](Cloth.md).bendingStiffness

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public float bendingStiffness;
```

### Description

Bending stiffness of the cloth.

Must be between zero and one. Setting the value to zero disables bending stiffness simulation.  
In many cases, when you want a cloth to be more stiff, actually reducing the number of vertices
will get you better results - and performance.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Cloth>().bendingStiffness = 1;
    }
}
```
