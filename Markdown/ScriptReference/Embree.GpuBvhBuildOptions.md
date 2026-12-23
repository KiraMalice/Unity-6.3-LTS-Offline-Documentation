---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Embree.GpuBvhBuildOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Embree.GpuBvhBuildOptions.html"
source_sha256: 62c2bb5cf862e5645b843d207cb51b72e8d5b26f67301428319f3331d61ae9ad
---

# GpuBvhBuildOptions

struct in
UnityEditor.Embree

## Declaration

```csharp

```

### Description

Options for bounding volume hierarchy (BVH) build.

### Properties

| Property | Description |
| --- | --- |
| [allowPrimitiveSplits](Embree.GpuBvhBuildOptions-allowPrimitiveSplits.md) | With this option enabled, Unity performs spatial splits. This increases the memory footprint, but the resulting BVH makes the ray tracing stage faster. |
| [isTopLevel](Embree.GpuBvhBuildOptions-isTopLevel.md) | With this option enabled, Unity builds a top level BVH (for instances). When disabled, it builds a bottom level BVH (for a Mesh). |
| [maxLeafSize](Embree.GpuBvhBuildOptions-maxLeafSize.md) | The maximum number of primitives allowed in a leaf node. |
| [minLeafSize](Embree.GpuBvhBuildOptions-minLeafSize.md) | The minimum number of primitives allowed in a leaf node. |
| [quality](Embree.GpuBvhBuildOptions-quality.md) | BVH build quality. |
