---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.SetRenderPipelineGlobalSettingsAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.SetRenderPipelineGlobalSettingsAsset.html"
source_sha256: ada2a4abb0c67d221e945e4d593a9af8001051cc6c8ba505c94a99d743215fef
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).SetRenderPipelineGlobalSettingsAsset

## Declaration

```csharp
public static void SetRenderPipelineGlobalSettingsAsset(Type renderPipelineType,
Rendering.RenderPipelineGlobalSettings newSettings);
```

## Declaration

```csharp
public static void SetRenderPipelineGlobalSettingsAsset(Rendering.RenderPipelineGlobalSettings newSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPipelineType | A valid [RenderPipeline](Rendering.RenderPipeline.md) type. |
| newSettings | A valid instance of the [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset to create the association or null to remove the association. |

### Description

The method sets the association between the given [RenderPipeline](Rendering.RenderPipeline.md) asset and the [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset.
