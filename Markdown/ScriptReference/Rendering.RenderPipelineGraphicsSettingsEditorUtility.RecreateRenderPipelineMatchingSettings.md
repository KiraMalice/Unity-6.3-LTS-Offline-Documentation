---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGraphicsSettingsEditorUtility.RecreateRenderPipelineMatchingSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGraphicsSettingsEditorUtility.RecreateRenderPipelineMatchingSettings.html"
source_sha256: d5532e4bbdfec4b7b6d11ebf6ff5e8ad66699cf6794c4033a4544c656453b406
---

# [RenderPipelineGraphicsSettingsEditorUtility](Rendering.RenderPipelineGraphicsSettingsEditorUtility.md).RecreateRenderPipelineMatchingSettings

## Declaration

```csharp
public static void RecreateRenderPipelineMatchingSettings(Rendering.IRenderPipelineGraphicsSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | A [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) used for filtering if current pipeline is using it and should be reconstructed. |

### Description

Force the current render pipeline to be reconstructed if the given settings is used by it.
