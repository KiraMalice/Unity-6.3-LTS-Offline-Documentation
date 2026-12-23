---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color32-g.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color32-g.html"
source_sha256: 80ff3d0f7467208dac2d70726c88b9fcb11eb7ee3eecdcf87309d2922259bb84
---

# [Color32](Color32.md).g

## Declaration

```csharp
public byte g;
```

### Description

Green component of the color.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Color32 color = Color.white;
    void Start()
    {
        color.g = 0;
    }
}
```
