---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color32-a.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color32-a.html"
source_sha256: 888c0bfdf276300fac328ed2c0b1246a2bd73389283adc84ac0a2e9cc76d3d8c
---

# [Color32](Color32.md).a

## Declaration

```csharp
public byte a;
```

### Description

Alpha component of the color.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Color32 color = Color.white;
    void Start()
    {
        color.a = 0;
    }
}
```
