---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransparencySortMode.CustomAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransparencySortMode.CustomAxis.html"
source_sha256: 77f92169224b67b3816c97fb0ae083ed4a7a2d0f7be4827a23890d054a2f8615
---

# [TransparencySortMode](TransparencySortMode.md).CustomAxis

## Declaration

```csharp

```

### Description

Sort objects based on distance along a custom axis.

Transparent objects are sorted based on distance along a custom axis. For example, you could specify this mode and the axis to be (0.0f, 1.0f, 0.0f). This will effectively make renderers sorted to the back as they go up in Y. This is a common feature of 2.5D games.  
  
Note: This has a lower priority compared to other sorting criterias such as [SortingLayer](SortingLayer.md).  
  
Additional resources: [Camera.transparencySortMode](Camera-transparencySortMode.md), [Camera.transparencySortAxis](Camera-transparencySortAxis.md), [GraphicsSettings.transparencySortMode](Rendering.GraphicsSettings-transparencySortMode.md).
