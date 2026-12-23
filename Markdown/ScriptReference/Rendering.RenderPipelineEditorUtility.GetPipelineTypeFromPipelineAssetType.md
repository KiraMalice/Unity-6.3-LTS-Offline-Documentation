---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineEditorUtility.GetPipelineTypeFromPipelineAssetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineEditorUtility.GetPipelineTypeFromPipelineAssetType.html"
source_sha256: a22ca0ae1ba0ad86b4724b2922f7dcde507917ef5a7ab273f7dede04f01a4d9c
---

# [RenderPipelineEditorUtility](Rendering.RenderPipelineEditorUtility.md).GetPipelineTypeFromPipelineAssetType

## Declaration

```csharp
public static Type GetPipelineTypeFromPipelineAssetType(Type pipelineAssetType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pipelineAssetType | A valid [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) type. |

### Returns

**Type**
The [RenderPipeline](Rendering.RenderPipeline.md) type that is used to define the [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) type.

### Description

Given a [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) type, returns the corresponding [RenderPipeline](Rendering.RenderPipeline.md) type.
