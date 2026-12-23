---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSTextureTable-motionVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSTextureTable-motionVectors.html"
source_sha256: d1e1aef43b892c8ce36155616e554b6c5186f39e89abfbb5f0b65270ba21799b
---

# [DLSSTextureTable](NVIDIA.DLSSTextureTable.md).motionVectors

## Declaration

```csharp
public Texture motionVectors;
```

### Description

The motion vectors requested by the [DLSSContext](NVIDIA.DLSSContext.md). Depending on the [DLSSFeatureFlags](NVIDIA.DLSSFeatureFlags.md) specified in [DLSSContext.initData](NVIDIA.DLSSContext-initData.md), this buffer can be a smaller scale or the full output resolution. This texture is mandatory and you must set it to a non-null value.
