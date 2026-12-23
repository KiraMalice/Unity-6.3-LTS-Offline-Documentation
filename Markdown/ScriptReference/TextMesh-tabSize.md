---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-tabSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-tabSize.html"
source_sha256: 9623a17f56cfa2e86c1d5a9872328d756b70109b42398430b0958f4f929b01d7
---

# [TextMesh](TextMesh.md).tabSize

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public float tabSize;
```

### Description

How much space will be inserted for a tab '\t' character. This is a multiplum of the 'spacebar' character offset.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().tabSize = 5;
    }
}
```
