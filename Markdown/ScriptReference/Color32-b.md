---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color32-b.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color32-b.html"
source_sha256: 0997b46305e4f1d4e353338dc7f747bd9549e3587f1d809867f87e71adcc8933
---

# [Color32](Color32.md).b

## Declaration

```csharp
public byte b;
```

### Description

Blue component of the color.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Color32 color = Color.white;
    void Start()
    {
        color.b = 0;
    }
}
```
