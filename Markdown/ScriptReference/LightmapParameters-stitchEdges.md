---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-stitchEdges.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-stitchEdges.html"
source_sha256: 2203f13ed9c64a2420dbdd49598675a335b6ea8617e6ac32ef9f4a6b8a9e94b5
---

# [LightmapParameters](LightmapParameters.md).stitchEdges

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public bool stitchEdges;
```

### Description

Whether pairs of edges should be stitched together.

When true, Enlighten Realtime Global Illumination identifies the pair of edges that should be stitched together and produces radiosity which is as smooth as possible across the seam. This parameter applies only to straight edges which run horizontally or vertically along chart boundaries in the atlas; the method is designed to work with rectangles which are axis-aligned in UV space.
