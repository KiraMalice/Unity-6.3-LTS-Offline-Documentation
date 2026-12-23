---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsForPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsForPipeline.html"
source_sha256: f69233fe83db4e27132f8cc9283bf6fdaca3acda351bcec84d76dc8f8ebb6339
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).TryGetRenderPipelineSettingsForPipeline

## Declaration

```csharp
public static bool TryGetRenderPipelineSettingsForPipeline(out TSettings settings);
```

## Declaration

```csharp
public static bool TryGetRenderPipelineSettingsForPipeline(Type renderPipelineType,
out TSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | The [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) settings object if found, or `null`. |
| renderPipelineType | A valid [RenderPipeline](Rendering.RenderPipeline.md) type. |

### Returns

**bool**
True if settings of type `TSettings` is available for registered for pipeline of type `TPipeline`.

### Description

Retrieves the settings object of type `TSettings` for the pipeline of type `TPipeline` if it is registered.

Note that it is not required that `TPipeline` is the currently active pipeline.
