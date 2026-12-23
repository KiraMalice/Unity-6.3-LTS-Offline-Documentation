---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.UpdateGraphicsSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.UpdateGraphicsSettings.html"
source_sha256: b65ade05d8b13a726039f93a75223103d17feff8a7f43461cb98f71959212d26
---

**Method group is Obsolete**

# [GraphicsSettings](Rendering.GraphicsSettings.md).UpdateGraphicsSettings

## Declaration

```csharp
Obsolete 


public static void UpdateGraphicsSettings(Rendering.RenderPipelineGlobalSettings newSettings,
Type renderPipelineType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| newSettings | The [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset to Register or Unregister if it is null. |
| renderPipelineType | The typeof [RenderPipeline](Rendering.RenderPipeline.md). |

### Description

Updates the RenderPIpelineGlobalSettingsAsset if the given asset is not null or unregisters the asset.
