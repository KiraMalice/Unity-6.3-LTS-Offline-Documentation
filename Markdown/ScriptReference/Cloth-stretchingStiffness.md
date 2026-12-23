---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-stretchingStiffness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-stretchingStiffness.html"
source_sha256: a5fb569948d5e4a4b20fab476c493cf482bb47b16f795d93fe5cfbd702d681e4
---

# [Cloth](Cloth.md).stretchingStiffness

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public float stretchingStiffness;
```

### Description

Stretching stiffness of the cloth.

Must be greater than zero and smaller or equal to one.  
In many cases, when you want a cloth to be more stiff, actually reducing the number of vertices
will get you better results - and performance.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Cloth>().stretchingStiffness = 1;
    }
}
```
