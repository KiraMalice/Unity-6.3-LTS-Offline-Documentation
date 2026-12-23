---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SupportedOnRenderPipelineAttribute.IsTypeSupportedOnRenderPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SupportedOnRenderPipelineAttribute.IsTypeSupportedOnRenderPipeline.html"
source_sha256: 27d11adec3e26692dbdd97a22404d643eb0d8bb7e23cfab111e5eb7b50abf095
---

# [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md).IsTypeSupportedOnRenderPipeline

## Declaration

```csharp
public static bool IsTypeSupportedOnRenderPipeline(Type type,
Type renderPipelineAssetType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type you want to check. |
| renderPipelineAssetType | [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) type. |

### Returns

**bool**
Returns `true` if the provided type is supported on the provided [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) type.

### Description

Use this method to determine whether a type has the [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md) attribute and determine whether a [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) type supports that attribute.
