---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-fontStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-fontStyle.html"
source_sha256: 6f0080aa2761a84ad429e1bf34fd47bee6acd0d3c978524cbbbfca1e3683dbbe
---

# [TextMesh](TextMesh.md).fontStyle

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public FontStyle fontStyle;
```

### Description

The font style to use (for dynamic fonts).

If this is set to a value other then normal, the font style set in the font importer is overriden with a custom style.
This is only supported for fonts set to use dynamic font rendering. Other fonts will always render in normal style.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().fontStyle = FontStyle.Bold;
    }
}
```
