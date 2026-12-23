---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.Index_operator.html"
source_sha256: 0f257927346e6e7708a61ffab2d89238bb4c95d2ee411662e25af3ce1f9af0a7
---

# [Quaternion](Quaternion.md).this[int]

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public float this[int];
```

### Description

Access the x, y, z, w components using [0], [1], [2], [3] respectively.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Quaternion p = new Quaternion();
        p[3] = 0.5f; // the same as p.w = 0.5
    }
}
```
