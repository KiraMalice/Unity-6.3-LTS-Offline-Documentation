---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowSamplingMode.CompareDepths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowSamplingMode.CompareDepths.html"
source_sha256: af991e81297b47518ffed8a1cbe34a3572bd9062831d01ba907823b11b0dab71
---

# [ShadowSamplingMode](Rendering.ShadowSamplingMode.md).CompareDepths

## Declaration

```csharp

```

### Description

Default shadow sampling mode: sampling with a comparison filter.

The texture and sampler should be declared with:
`UNITY_DECLARE_SHADOWMAP(_Shadowmap);`  
  
and sampled with:
`UNITY_SAMPLE_SHADOW(_Shadowmap, half3(uv, depth_for_comparison));`.
