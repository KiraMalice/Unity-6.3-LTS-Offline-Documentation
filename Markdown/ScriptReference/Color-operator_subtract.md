---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-operator_subtract.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-operator_subtract.html"
source_sha256: 693b92fb31cae64c11a21d574601b17e0bd2924b52b67ff72de48b427bede04a
---

# [Color](Color.md).operator -

## Declaration

```csharp
public static Color operator -(Color a,
Color b);
```

### Description

Subtracts color `b` from color `a`. Each component is subtracted separately.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color redColor = Color.magenta - Color.blue;
    }
}
```
