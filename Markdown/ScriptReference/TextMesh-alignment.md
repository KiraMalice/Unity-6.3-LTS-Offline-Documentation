---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-alignment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-alignment.html"
source_sha256: 08d466022ab0cfa595c810c90fd1ff28b3ba300367163e6d479ddcb503d88d05
---

# [TextMesh](TextMesh.md).alignment

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public TextAlignment alignment;
```

### Description

How lines of text are aligned (Left, Right, Center).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().alignment = TextAlignment.Left;
    }
}
```
