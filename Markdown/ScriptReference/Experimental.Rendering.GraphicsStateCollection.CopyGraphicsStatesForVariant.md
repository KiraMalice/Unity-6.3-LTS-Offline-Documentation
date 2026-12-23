---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.CopyGraphicsStatesForVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.CopyGraphicsStatesForVariant.html"
source_sha256: b14924f79a9bed4d9cbc9d4c92f684a850d43081bfd8348c4feecea3ea85d461
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).CopyGraphicsStatesForVariant

## Declaration

```csharp
public bool CopyGraphicsStatesForVariant(Shader srcShader,
Rendering.PassIdentifier srcPassId,
LocalKeyword[] srcKeywords,
Shader dstShader,
Rendering.PassIdentifier dstPassId,
LocalKeyword[] dstKeywords);
```

## Declaration

```csharp
public bool CopyGraphicsStatesForVariant(Experimental.Rendering.GraphicsStateCollection.ShaderVariant srcVariant,
Experimental.Rendering.GraphicsStateCollection.ShaderVariant dstVariant);
```

### Parameters

| Parameter | Description |
| --- | --- |
| srcShader | Shader used in the source variant. |
| srcPassId | PassIdentifier used in the source variant. |
| srcKeywords | [LocalKeyword](Rendering.LocalKeyword.md) array of keywords used in the source variant. |
| srcVariant | Source variant to copy from. |
| dstShader | Shader used in the destination variant. |
| dstPassId | PassIdentifier used in the destination variant. |
| dstKeywords | [LocalKeyword](Rendering.LocalKeyword.md) array of keywords used in the destination variant. |
| dstVariant | Destination variant to copy to. |

### Returns

**bool**
True if at least one new graphics state was copied, false otherwise.

### Description

Copy all the graphics states from the source variant to the destination variant.

If the destination shader variant does not yet exist in the collection, then it will be added.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class CopyGraphicsStatesExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;
    public GraphicsStateCollection.ShaderVariant srcVariant;

    void Start()
    {
        if (graphicsStateCollection.ContainsVariant(srcVariant.shader, srcVariant.passId, srcVariant.keywords))
        {
            List<GraphicsStateCollection.ShaderVariant> variants = new List<GraphicsStateCollection.ShaderVariant>();
            graphicsStateCollection.GetVariants(variants);
            foreach (var dstVariant in variants)
            {
                graphicsStateCollection.CopyGraphicsStatesForVariant(srcVariant, dstVariant);
            }
        }
        else
        {
            Debug.Log("srcVariant was not found in graphicsStateCollection! No graphics states were copied.");
        }
    }
}
```

Additional resources: [GetGraphicsStatesForVariant](Experimental.Rendering.GraphicsStateCollection.GetGraphicsStatesForVariant.md), [AddGraphicsStateForVariant](Experimental.Rendering.GraphicsStateCollection.AddGraphicsStateForVariant.md).
