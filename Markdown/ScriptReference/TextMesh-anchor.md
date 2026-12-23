---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-anchor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-anchor.html"
source_sha256: dcb2d5d817a255c84dcb50302727e10487ad56057260f9a702cfcbf0a7a58ed5
---

# [TextMesh](TextMesh.md).anchor

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public TextAnchor anchor;
```

### Description

Which point of the text shares the position of the Transform.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().anchor = TextAnchor.MiddleCenter;
    }
}
```
