---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.TryGetRenderPipelineSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.TryGetRenderPipelineSettings.html"
source_sha256: 3d0aec39b84385cc3f18690273fb9693a15f5412b03bff73064f0c71cd23d03a
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).TryGetRenderPipelineSettings

## Declaration

```csharp
public static bool TryGetRenderPipelineSettings(out T settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| setting | The found [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md). Null if not found. |

### Returns

**bool**
True if the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) is currently available and registered for the given pipeline.

### Description

Gets a [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) from the [GraphicsSettings](Rendering.GraphicsSettings.md) and returns if the setting is found.
