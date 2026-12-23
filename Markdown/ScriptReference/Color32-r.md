---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color32-r.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color32-r.html"
source_sha256: add4b9fe1247765f08d4bb3e68d31c637028f3e658ab7a1f24e6c067fbfd4172
---

# [Color32](Color32.md).r

## Declaration

```csharp
public byte r;
```

### Description

Red component of the color.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Color32 color = Color.white;
    void Start()
    {
        color.r = 0;
    }
}
```
