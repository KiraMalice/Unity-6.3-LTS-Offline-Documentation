---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-allConfiguredRenderPipelines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-allConfiguredRenderPipelines.html"
source_sha256: 8d0ff4ccc49ac4fa4dc3d53108b08e45c33ae3ef0081f2043e4d297556c9f0fd
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).allConfiguredRenderPipelines

## Declaration

```csharp
public static RenderPipelineAsset[] allConfiguredRenderPipelines;
```

### Description

An array containing the [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) instances that describe the default render pipeline and any quality level overrides.

The default render pipeline is defined in [GraphicsSettings.defaultRenderPipeline](Rendering.GraphicsSettings-defaultRenderPipeline.md). The override render pipeline for the current quality level is defined in [QualitySettings.renderPipeline](QualitySettings-renderPipeline.md), or you can request the override value for a given quality level with [QualitySettings.GetRenderPipelineAssetAt](QualitySettings.GetRenderPipelineAssetAt.md).  
  
This property returns all instances of [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) that are assigned to these fields. The same [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) can appear in this array more than once, if it is assigned to more than one field.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class AllConfiguredRenderPipelinesExample : MonoBehaviour
{
    void Start()
    {
        Debug.Log("All Render Pipeline Assets that define the default render pipeline, or an override: ");
        foreach (var asset in GraphicsSettings.allConfiguredRenderPipelines)
        {
            Debug.Log(asset.name);
        }
    }
}
```

Additional resources: [How to get, set, and configure the active render pipeline](../Manual/srp-setting-render-pipeline-asset.md), [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md), [GraphicsSettings.defaultRenderPipeline](Rendering.GraphicsSettings-defaultRenderPipeline.md), [QualitySettings.renderPipeline](QualitySettings-renderPipeline.md).
