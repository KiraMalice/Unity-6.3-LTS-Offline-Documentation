---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsFromInterfaceForPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorGraphicsSettings.TryGetRenderPipelineSettingsFromInterfaceForPipeline.html"
source_sha256: 9d9bf1baa5e8e8e362204d3d569bb2f64d019bcf7fcf3a4977aac5f8caf97c82
---

# [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md).TryGetRenderPipelineSettingsFromInterfaceForPipeline

## Declaration

```csharp
public static bool TryGetRenderPipelineSettingsFromInterfaceForPipeline(Type renderPipelineType,
out TSettingsInterfaceType[] settings);
```

## Declaration

```csharp
public static bool TryGetRenderPipelineSettingsFromInterfaceForPipeline(out TSettingsInterfaceType[] settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | The array of the settings objects of type `TSettingsInterfaceType` if found, or `null`. |
| renderPipelineType | A valid [RenderPipeline](Rendering.RenderPipeline.md) type. |

### Returns

**bool**
True if any settings of type `TSettings` are available and registered for the pipeline of type `TPipeline`.

### Description

Retrieves the array of the settings objects of type `TSettingsInterfaceType` for the pipeline of type `TPipeline` if they are registered.

Note that it is not required that `TPipeline` is the currently active pipeline.
