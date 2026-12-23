---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-lineSpacing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-lineSpacing.html"
source_sha256: 8f17e4865280c235bcf01da90769ef8d5819c69ef7fa3c9a1c4211984142af06
---

# [TextMesh](TextMesh.md).lineSpacing

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public float lineSpacing;
```

### Description

How much space will be in-between lines of text.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().lineSpacing = 10;
    }
}
```
