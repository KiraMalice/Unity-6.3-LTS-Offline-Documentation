---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.PopulateRenderPipelineGraphicsSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.PopulateRenderPipelineGraphicsSettings.html"
source_sha256: 16361245e62eeaf7b84379ce432e2d73c93cc75fbb14e5421572e7dc9af0f399
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).PopulateRenderPipelineGraphicsSettings

## Declaration

```csharp
public static void PopulateRenderPipelineGraphicsSettings(Rendering.RenderPipelineGlobalSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | A valid asset with [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md) targetting a valid [RenderPipelineAsset](Rendering.RenderPipelineAsset.md). |

### Description

Fills the settingsList with all the available [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) that are supported for the [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset.
