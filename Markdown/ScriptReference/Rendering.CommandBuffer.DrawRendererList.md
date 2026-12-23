---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DrawRendererList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DrawRendererList.html"
source_sha256: 97528eabfba8b23d3fe4f879ace305520b84d943dcba0d084d2023db4b8b69b9
---

# [CommandBuffer](Rendering.CommandBuffer.md).DrawRendererList

## Declaration

```csharp
public void DrawRendererList(Rendering.RendererList rendererList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rendererList | The RendererList to draw. |

### Description

Adds a "draw renderer list" command.

This command schedules the drawing of visible GameObjects in a RendererList. To create a RendererList, see [ScriptableRenderContext.CreateRendererList](Rendering.ScriptableRenderContext.CreateRendererList.md).
