---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableCullingParameters-cullingOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableCullingParameters-cullingOptions.html"
source_sha256: 76c1e7b0fb290d9f001deeb3d0795c00b5b620a3721dd7c294de51789f0ebf15
---

# [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md).cullingOptions

## Declaration

```csharp
public Rendering.CullingOptions cullingOptions;
```

### Description

Flags to configure a culling operation in the Scriptable Render Pipeline.

Unity sets some of the [CullingOptions](Rendering.CullingOptions.md) flags with default values, and others depending on the properties of the [Camera](Camera.md) from which you obtained the [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md) struct. You can override these values before performing the culling operation.  
  
The following example demonstrates how to retrieve a ScriptableCullingParameters object from a Camera, disable occlusion culling on the ScriptableCullingParameters object by unsetting the CullingOptions.OcclusionCull flag, and then use the ScriptableCullingParameters object in a culling operation.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleRenderPipelineInstance : RenderPipeline
{
    public ExampleRenderPipelineInstance()
    {
    }

    protected override void Render(ScriptableRenderContext context, Camera[] cameras)
    {
        // Get the culling parameters from the desired Camera
        if (cameras[0].TryGetCullingParameters(out var cullingParameters))
        {
            // Disable occlusion culling
            cullingParameters.cullingOptions &= ~CullingOptions.OcclusionCull;

            // Schedule the cull operation
            CullingResults cullingResults = context.Cull(ref cullingParameters);

            // Place code that schedules drawing operations using the CullingResults struct here
            // See ScriptableRenderContext.DrawRenderers for details and examples
            // …

            // Execute all of the scheduled operations, in order
            context.Submit();
        }
    }
}
```

Additional resources: [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md), [Camera](Camera.md).
