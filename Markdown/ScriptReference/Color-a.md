---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-a.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-a.html"
source_sha256: 3e998b012a31d8edc68dd8c6881a78cb434d10e4de983923f67e484d3a1b7e44
---

# [Color](Color.md).a

## Declaration

```csharp
public float a;
```

### Description

Alpha component of the color (0 is transparent, 1 is opaque).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public Color color = Color.white;

    void Start()
    {
        color.a = 0.42f;
    }
}
```
