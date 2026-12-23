---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.GetSupportedRenderPipelineGraphicsSettingsTypesForPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.GetSupportedRenderPipelineGraphicsSettingsTypesForPipeline.html"
source_sha256: 598994c330622f7be823564b7a11bb814de59b1c2fbeacb23784311f5bd93406
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).GetSupportedRenderPipelineGraphicsSettingsTypesForPipeline

## Declaration

```csharp
public static IEnumerable<Type> GetSupportedRenderPipelineGraphicsSettingsTypesForPipeline();
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPipelineAssetType | A valid [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) type. |

### Returns

**IEnumerable<Type>**
The available [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) for `T`

### Description

Retrieves the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) available for the given [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).

Note that it is not required that `T` is the currently active pipeline.
