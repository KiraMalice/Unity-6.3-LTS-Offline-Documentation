---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-operator_add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-operator_add.html"
source_sha256: cf8a10b248669f60be8eb81918a67069fcf005fcfb8a04f392e8810fcd2880b3
---

# [Color](Color.md).operator +

## Declaration

```csharp
public static Color operator +(Color a,
Color b);
```

### Description

Adds two colors together. Each component is added separately.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color magenta = Color.blue + Color.red;
    }
}
```
