---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.AddGraphicsStateForVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.AddGraphicsStateForVariant.html"
source_sha256: 5feca6b60a6dfd21b04aa0cbc43226dc9699e6eb8b4e543a687d3deefab3d77b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).AddGraphicsStateForVariant

## Declaration

```csharp
public bool AddGraphicsStateForVariant(Shader shader,
Rendering.PassIdentifier passId,
LocalKeyword[] keywords,
Experimental.Rendering.GraphicsStateCollection.GraphicsState setup);
```

## Declaration

```csharp
public bool AddGraphicsStateForVariant(Experimental.Rendering.GraphicsStateCollection.ShaderVariant variant,
Experimental.Rendering.GraphicsStateCollection.GraphicsState setup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader used in associated variant. |
| passId | PassIdentifier used in associated variant. |
| keywords | [LocalKeyword](Rendering.LocalKeyword.md) array of keywords used in associated variant. |
| variant | Shader variant that the graphics state should be associated with. |
| setup | GraphicsState to add. |

### Returns

**bool**
Returns true if a new graphics state was added to the collection, false otherwise.

### Description

Adds a new graphics state associated with a shader variant.

If the specified shader variant does not yet exist in the collection, then it will be added.
Additional resources: [GetGraphicsStatesForVariant](Experimental.Rendering.GraphicsStateCollection.GetGraphicsStatesForVariant.md).

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class AddGraphicsStateExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;
    public GraphicsStateCollection.ShaderVariant variant;

    void Start()
    {
        if (graphicsStateCollection.ContainsVariant(variant.shader, variant.passId, variant.keywords))
        {
            List<GraphicsStateCollection.GraphicsState> states = new List<GraphicsStateCollection.GraphicsState>();
            graphicsStateCollection.GetGraphicsStatesForVariant(variant, states);
            foreach (var state in states)
            {
                // Add a new modified version of each existing state for this variant
                GraphicsStateCollection.GraphicsState newState = state;
                newState.wireframe = true;
                graphicsStateCollection.AddGraphicsStateForVariant(variant, newState);
            }
        }
        else
        {
            Debug.Log("variant was not found in graphicsStateCollection! No graphics states were added.");
        }
    }
}
```
