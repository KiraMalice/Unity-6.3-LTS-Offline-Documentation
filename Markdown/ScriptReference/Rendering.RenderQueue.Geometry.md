---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderQueue.Geometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderQueue.Geometry.html"
source_sha256: 6b9c7f94eded21877d6d81a70d0e2a7d136385f348dda5e83ebbcca5ed234b4f
---

# [RenderQueue](Rendering.RenderQueue.md).Geometry

## Declaration

```csharp

```

### Description

`Geometry` is a predefined render queue that Unity uses for opaque geometry.

This render queue is the default that Unity uses to render all opaque materials. The `Geometry` render queue has a default value of 2000. You can change this value using the [Material.renderQueue](Material-renderQueue.md) or [Shader.renderQueue](Shader-renderQueue.md) APIs.  
  
You can apply an offset to the default value. This offset must have a value between -500 and +500 to be considered opaque by Unity. Values outside this range fall back into other [RenderQueue](Rendering.RenderQueue.md) categories like [RenderQueue.Background](Rendering.RenderQueue.Background.md).  
  
Additional resources: [Material.renderQueue](Material-renderQueue.md), [Shader.renderQueue](Shader-renderQueue.md), [subshader tags](../Manual/SL-SubShaderTags.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class RenderQueueExample : MonoBehaviour
{
    public Material material;
    public int renderQueueOffset;

    void Start()
    {
        if (material != null)
        {
            // Adjust the render queue using the specified offset
            material.renderQueue = (int)(RenderQueue.Geometry + renderQueueOffset);
        }
    }
}
```

Assigns a custom render queue to a material, to force the sorting of objects rendered with this material.
