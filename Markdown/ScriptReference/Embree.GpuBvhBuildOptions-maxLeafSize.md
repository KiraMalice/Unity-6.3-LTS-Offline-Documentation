---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Embree.GpuBvhBuildOptions-maxLeafSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Embree.GpuBvhBuildOptions-maxLeafSize.html"
source_sha256: 233e3cdc1472562b72a2fe71ec87e6fc6203b61a31d0accdf4a27a9d3f425de1
---

# [GpuBvhBuildOptions](Embree.GpuBvhBuildOptions.md).maxLeafSize

## Declaration

```csharp
public uint maxLeafSize;
```

### Description

The maximum number of primitives allowed in a leaf node.

If this value is more than 1, the BVH builder can pack multiple triangles into a node, but it only does so when the increase preserves the traversal performance. Default value: 1.
