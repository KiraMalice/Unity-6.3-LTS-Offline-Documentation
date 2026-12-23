---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.TryGetCurrentRenderPipelineGlobalSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.TryGetCurrentRenderPipelineGlobalSettings.html"
source_sha256: 41a0ff7d9a126461fcdc8ba7dd7e0f42a1241263ddc1a32d2a33272a4c1bf3c0
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).TryGetCurrentRenderPipelineGlobalSettings

## Declaration

```csharp
public static bool TryGetCurrentRenderPipelineGlobalSettings(out Rendering.RenderPipelineGlobalSettings asset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| currentRenderPipelineGlobalSettings | The global setting if succeed. |

### Returns

**bool**
True, if the global setting has been found.

### Description

Obtains the current active pipeline [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md).
