---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderingLayerMask-value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderingLayerMask-value.html"
source_sha256: 856f3e1e7d45a59b58c8b7f2e9d9026dc7bd2431d7a2fc941b5e0d343b685e3f
---

# [RenderingLayerMask](RenderingLayerMask.md).value

## Declaration

```csharp
public uint value;
```

### Description

Converts a layer mask value to an integer value.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    // Set the rendering layer mask for MeshRenderer

    RenderingLayerMask mask = 1 << 10;
    void Start()
    {
        GetComponent<MeshRenderer>().renderingLayerMask = mask;
    }
}
```
