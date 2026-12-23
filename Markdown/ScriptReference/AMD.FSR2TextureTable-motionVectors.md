---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.FSR2TextureTable-motionVectors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.FSR2TextureTable-motionVectors.html"
source_sha256: a2696c43263f8846ae87ab0027f87a3cf35abdfe2490a588514526b415261438
---

# [FSR2TextureTable](AMD.FSR2TextureTable.md).motionVectors

## Declaration

```csharp
public Texture motionVectors;
```

### Description

The motion vectors requested by the [FSR2Context](AMD.FSR2Context.md). Depending on the AMD.FSR2FeatureFlags specified in [FSR2Context.initData](AMD.FSR2Context-initData.md), this buffer can be a smaller scale or the full output resolution. This texture is mandatory and you must set it to a non-null value.
