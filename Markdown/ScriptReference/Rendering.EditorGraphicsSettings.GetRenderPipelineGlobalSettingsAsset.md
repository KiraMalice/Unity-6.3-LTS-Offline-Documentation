---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.GetRenderPipelineGlobalSettingsAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.GetRenderPipelineGlobalSettingsAsset.html"
source_sha256: 2278ce12c9b6ef37d7f1df33890539958bcd58ed82ebaf852a6697c44e306d14
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).GetRenderPipelineGlobalSettingsAsset

## Declaration

```csharp
public static Rendering.RenderPipelineGlobalSettings GetRenderPipelineGlobalSettingsAsset(Type renderPipelineType);
```

## Declaration

```csharp
public static Rendering.RenderPipelineGlobalSettings GetRenderPipelineGlobalSettingsAsset();
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPipelineType | The type of the [RenderPipeline](Rendering.RenderPipeline.md) asset to get the [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset from. |

### Returns

**RenderPipelineGlobalSettings**
The asset reference.

### Description

Gets the [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset registered for the given [RenderPipeline](Rendering.RenderPipeline.md) asset.
