---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RendererListParams-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RendererListParams-ctor.html"
source_sha256: fc2be1e8a2aea1845328266371ffe55208d198a358bac7321f60d115cbcf2893
---

# RendererListParams Constructor

## Declaration

```csharp
public RendererListParams(Rendering.CullingResults cullingResults,
Rendering.DrawingSettings drawSettings,
Rendering.FilteringSettings filteringSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cullingResults | The set of visible objects to draw. You typically obtain this from [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md). |
| drawSettings | A struct that describes how to draw the objects. |
| filteringSettings | A struct that describes how to filter the set of visible objects, so that Unity only draws a subset. |

### Description

Create a RendererListParams struct.
