---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsRawShadowDepthSampling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsRawShadowDepthSampling.html"
source_sha256: 9536bb7f103e0dcb2228eaca09475fd949b6e93acded8559306c6729fe316b9f
---

# [SystemInfo](SystemInfo.md).supportsRawShadowDepthSampling

## Declaration

```csharp
public static bool supportsRawShadowDepthSampling;
```

### Description

Is sampling raw depth from shadowmaps supported? (Read Only)

Some platforms (most notably Direct3D 9) can not sample raw depth value from a shadowmap.  
  
Additional resources: [CommandBuffer.SetShadowSamplingMode](Rendering.CommandBuffer.SetShadowSamplingMode.md).
