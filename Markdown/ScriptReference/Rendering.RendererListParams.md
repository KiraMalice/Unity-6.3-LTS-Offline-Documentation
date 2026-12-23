---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RendererListParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RendererListParams.html"
source_sha256: 4575a799e8bceb5fb4c3d8bf8cfc9ac0bc47b3088807b3c8cdf23f4ecdcb4e8f
---

# RendererListParams

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A low-level struct holding the arguments needed to create a [RendererList](Rendering.RendererList.md).

To create a [RendererList](Rendering.RendererList.md) object, fill this struct and pass it to [ScriptableRenderContext.CreateRendererList](Rendering.ScriptableRenderContext.CreateRendererList.md).   
  
Alternatively, if you use the render graph system, pass this struct to [RenderGraph.CreateRendererList](https://docs.unity3d.com/Packages/com.unity.render-pipelines.core@latest/index.html?subfolder=/api/UnityEngine.Rendering.RenderGraphModule.RenderGraph.html#UnityEngine_Rendering_RenderGraphModule_RenderGraph_CreateRendererList_UnityEngine_Rendering_RendererListParams__). For more information about RenderGraph, refer to [The render graph system](https://docs.unity3d.com/Packages/com.unity.render-pipelines.core@latest/index.html?subfolder=/manual/render-graph-system.html) .  
  
In terms of usage, this struct is similar to [RendererListDesc](Rendering.RendererUtils.RendererListDesc.md), only lower level and more closely tied to engine internals. Use this struct instead of [RendererListDesc](Rendering.RendererUtils.RendererListDesc.md) if you need access to advanced properties such as [FilteringSettings.sortingLayerRange](Rendering.FilteringSettings-sortingLayerRange.md).  
  
The example illustrates how `RendererListParams` can be used. Follow these steps:

1. Save the example code in your project as `SimpleRenderPipelineAsset.cs`.
2. Use the `RenderPipeline/Create SimpleRenderPipelineAsset` menu item to create the render pipeline asset.
3. Go to Project Settings > Graphics, and assign the created asset as the \*\*Default Render Pipeline Asset\*\*.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;

public class SimpleRenderPipelineAsset : RenderPipelineAsset<SimpleRenderPipeline>
{
#if UNITY_EDITOR
    [UnityEditor.MenuItem("RenderPipeline/Create SimpleRenderPipelineAsset")]
    static void CreateSimpleRenderLoop()
    {
        var instance = CreateInstance<SimpleRenderPipelineAsset>();
        UnityEditor.AssetDatabase.CreateAsset(instance, "Assets/SimpleRenderPipeline.asset");
    }
#endif

    protected override RenderPipeline CreatePipeline() => new SimpleRenderPipeline();
}

public class SimpleRenderPipeline : RenderPipeline
{
    protected override void Render(ScriptableRenderContext context, List<Camera> cameras)
    {
        foreach (var camera in cameras)
        {
            if (!camera.TryGetCullingParameters(out var cullingParams))
                continue;
            
            CullingResults cullingResults = context.Cull(ref cullingParams);
            context.SetupCameraProperties(camera);

            var cmd = new CommandBuffer();
            cmd.ClearRenderTarget(true, true, Color.red);
            
            // Draws visible MeshRenderers that use the built-in Default-Material/Default-Diffuse material.
            DrawingSettings drawingSettings = new DrawingSettings(new ShaderTagId("ForwardBase"), new SortingSettings(camera));
            FilteringSettings filteringSettings = new FilteringSettings(RenderQueueRange.opaque);
            var rendererListParams = new RendererListParams(cullingResults, drawingSettings, filteringSettings);
            var rendererList = context.CreateRendererList(ref rendererListParams);
            
            cmd.DrawRendererList(rendererList);
            context.ExecuteCommandBuffer(cmd);
            cmd.Release();
            context.Submit();
        }
    }
}
```

Additional resources: [RendererList](Rendering.RendererList.md), [ScriptableRenderContext.CreateRendererList](Rendering.ScriptableRenderContext.CreateRendererList.md).

### Static Properties

| Property | Description |
| --- | --- |
| [Invalid](Rendering.RendererListParams.Invalid.md) | Returns an empty RendererListParams. |

### Properties

| Property | Description |
| --- | --- |
| [cullingResults](Rendering.RendererListParams-cullingResults.md) | The set of visible objects to draw. You typically obtain this from ScriptableRenderContext.Cull. |
| [drawSettings](Rendering.RendererListParams-drawSettings.md) | A struct that describes how to draw the objects. |
| [filteringSettings](Rendering.RendererListParams-filteringSettings.md) | A struct that describes how to filter the set of visible objects, so that Unity only draws a subset. |
| [isPassTagName](Rendering.RendererListParams-isPassTagName.md) | If set to true, tagName specifies a Pass Tag. Otherwise, tagName specifies a SubShader Tag. |
| [stateBlocks](Rendering.RendererListParams-stateBlocks.md) | An array of structs that describe which parts of the GPU's render state to override. |
| [tagName](Rendering.RendererListParams-tagName.md) | The name of a SubShader Tag or Pass Tag. |
| [tagValues](Rendering.RendererListParams-tagValues.md) | An array of ShaderTagId structs, where the name is the value of a given SubShader Tag or Pass Tag. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RendererListParams](Rendering.RendererListParams-ctor.md) | Create a RendererListParams struct. |
