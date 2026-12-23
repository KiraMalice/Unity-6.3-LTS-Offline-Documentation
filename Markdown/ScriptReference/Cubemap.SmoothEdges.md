---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap.SmoothEdges.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap.SmoothEdges.html"
source_sha256: e35320a3742c19f18ea61c142e8e58259880cb38c744f3bff13a1dae61d6c9a8
---

# [Cubemap](Cubemap.md).SmoothEdges

## Declaration

```csharp
public void SmoothEdges(int smoothRegionWidthInPixels = 1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| smoothRegionWidthInPixels | Pixel distance at edges over which to apply smoothing. |

### Description

Performs smoothing of near edge regions.

Helps to compensate lack of linear interpolation across the edges of cubemap in GPU.  
  
Usually you will want to call this method for the cubemap which is going to be used for glossy reflections.
