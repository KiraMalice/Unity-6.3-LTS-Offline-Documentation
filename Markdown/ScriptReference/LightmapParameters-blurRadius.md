---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-blurRadius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-blurRadius.html"
source_sha256: 8af48f4641685ead283517fd03d809da0036a85072cd07abe2da1a48ae4a2248
---

# [LightmapParameters](LightmapParameters.md).blurRadius

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public int blurRadius;
```

### Description

The radius (in texels) of the post-processing filter that blurs baked direct lighting.

The filter is aware of geometry and visibility between texels and thus light leaking is reduced. In general, a value in the range from 2 to 8 leads to good results. Note that the processing time depends on the filter size squared and thus larger values should be avoided.
