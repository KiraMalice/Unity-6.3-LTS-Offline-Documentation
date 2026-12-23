---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGlobalSettings.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGlobalSettings.Contains.html"
source_sha256: 0e49d85965cc88a97fa39a34325dc6ffe095b6a19115c91cf9d7b85ab9481642
---

# [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md).Contains

## Declaration

```csharp
protected bool Contains(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | A valid ISRPGraphicsSetting type. |

### Returns

**bool**
True if the type exists, otherwise false.

### Description

If the given ISRPGraphicsSetting type is present in this [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) instance.
