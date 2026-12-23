---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-characterSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-characterSize.html"
source_sha256: 0186db84fbe18ade0ce299e8e11dde762663ba2e072cb08745b8994fca616506
---

# [TextMesh](TextMesh.md).characterSize

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public float characterSize;
```

### Description

The size of each character (This scales the whole text).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().characterSize = 10;
    }
}
```
