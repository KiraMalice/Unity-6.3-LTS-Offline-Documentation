---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-font.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-font.html"
source_sha256: 216f8f475c14d64d17548d6ca0790f2af15f816ab305c9e86135037580fc6c71
---

# [TextMesh](TextMesh.md).font

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public Font font;
```

### Description

The [Font](Font.md) used.

Additional resources: [text mesh component](../Manual/class-TextMesh.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Set the text of the attached Text mesh
        Font newFont = new Font();
        GetComponent<TextMesh>().font = newFont;
    }
}
```
