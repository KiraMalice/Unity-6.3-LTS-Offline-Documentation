---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Embree.GpuBvhBuildOptions-minLeafSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Embree.GpuBvhBuildOptions-minLeafSize.html"
source_sha256: 536cf49e7473ab8ad18cbe72a0f7d6021edfe409eedf845892cd10f0a116a444
---

# [GpuBvhBuildOptions](Embree.GpuBvhBuildOptions.md).minLeafSize

## Declaration

```csharp
public uint minLeafSize;
```

### Description

The minimum number of primitives allowed in a leaf node.

Increase this value to decrease the BVH's memory footprint at the expense of ray tracing performance. Default value: 1.
