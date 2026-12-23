---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Embree.GpuBvhBuildOptions-allowPrimitiveSplits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Embree.GpuBvhBuildOptions-allowPrimitiveSplits.html"
source_sha256: cdaf6d88f68fe850b3eb45972e140a4e98ef807254156b7b50ae667866142cae
---

# [GpuBvhBuildOptions](Embree.GpuBvhBuildOptions.md).allowPrimitiveSplits

## Declaration

```csharp
public bool allowPrimitiveSplits;
```

### Description

With this option enabled, Unity performs spatial splits. This increases the memory footprint, but the resulting BVH makes the ray tracing stage faster.
