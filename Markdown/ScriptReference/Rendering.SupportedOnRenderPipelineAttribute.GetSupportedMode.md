---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SupportedOnRenderPipelineAttribute.GetSupportedMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SupportedOnRenderPipelineAttribute.GetSupportedMode.html"
source_sha256: 5099bebca601c0b6ce26735692508d36b65c60d74ccbf2f0bb9e03ac503268e9
---

# [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md).GetSupportedMode

## Declaration

```csharp
public Rendering.SupportedOnRenderPipelineAttribute.SupportedMode GetSupportedMode(Type renderPipelineAssetType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPipelineAssetType | The `RenderPipelineAsset` you want to check. |

### Returns

**SupportedMode**
Whether the `RenderPipelineAsset` or its base `RenderPipelineAsset` supports the attribute.

### Description

Use `SupportedOnRenderPipelineAttribute.GetSupportedMode` to find out whether a [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) supports the attribute.
