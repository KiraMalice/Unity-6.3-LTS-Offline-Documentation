---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GetGraphicsStatesForVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GetGraphicsStatesForVariant.html"
source_sha256: e5543007366e0e8a4af86eeb77984795230cde75bc9673b6545ef30faf32a382
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).GetGraphicsStatesForVariant

## Declaration

```csharp
public void GetGraphicsStatesForVariant(Shader shader,
Rendering.PassIdentifier passId,
LocalKeyword[] keywords,
List<GraphicsState> results);
```

## Declaration

```csharp
public void GetGraphicsStatesForVariant(Experimental.Rendering.GraphicsStateCollection.ShaderVariant variant,
List<GraphicsState> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader used in the variant. |
| passId | PassIdentifier used in the variant. |
| keywords | [LocalKeyword](Rendering.LocalKeyword.md) array of keywords used in the variant. |
| results | [GraphicsState](Experimental.Rendering.GraphicsStateCollection.GraphicsState.md) list to populate. |
| variant | The input shader variant. |

### Description

Populate given list with graphics states associated with an input shader variant.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class GetGraphicsStatesExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;

    void Start()
    {
        List<GraphicsStateCollection.ShaderVariant> variants = new List<GraphicsStateCollection.ShaderVariant>();
        graphicsStateCollection.GetVariants(variants);
        foreach (var variant in variants)
        {
            List<GraphicsStateCollection.GraphicsState> states = new List<GraphicsStateCollection.GraphicsState>();
            graphicsStateCollection.GetGraphicsStatesForVariant(variant, states);
        }
    }
}
```

Additional resources: [GetGraphicsStateCountForVariant](Experimental.Rendering.GraphicsStateCollection.GetGraphicsStateCountForVariant.md), [AddGraphicsStateForVariant](Experimental.Rendering.GraphicsStateCollection.AddGraphicsStateForVariant.md).
