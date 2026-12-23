---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GetVariants.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GetVariants.html"
source_sha256: 3c180874dd686f98361e26440b2419c4769759674c668749e94cf636ebdc4371
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).GetVariants

## Declaration

```csharp
public void GetVariants(List<ShaderVariant> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| results | [ShaderVariant](Experimental.Rendering.GraphicsStateCollection.ShaderVariant.md) list to be populated. |

### Description

Populate given list with shader variants contained in the collection.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class GetVariantsExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;

    void Start()
    {
        List<GraphicsStateCollection.ShaderVariant> variants = new List<GraphicsStateCollection.ShaderVariant>();
        graphicsStateCollection.GetVariants(variants);
        Debug.Log("Collection contains " + variants.Count + " variants.");
    }
}
```
