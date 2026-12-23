---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters.AntiAliasingSamples.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters.AntiAliasingSamples.html"
source_sha256: c99c54c6dac9b87a53d92bec33a6d595304cd027d59b8dcdcdd635470a09af8c
---

# AntiAliasingSamples

enumeration

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp

```

### Description

The number of sub-texel positions to use when sampling a lightmap texel.

The number of sub-texel positions to use when sampling a lightmap texel. Values higher than 1 will use supersampling to improve lightmap quality and reduce artifacts related to aliasing.   
   
  
  
The default value of 4 should be sufficient to remove the majority of aliasing issues. However, in some cases it may be necessary to increase the number of sub-texel sample positions. This can be particularly useful where "jaggy" edges in direct lighting can be observed. Typically this is more visible when using baked shadows.   
   
  
  
Note that memory usage increases proportionally to the number of samples used. Using high values in large Scenes may therefore increase the chance that lightmap bakes do not complete, especially when using large lightmap texture sizes.   
  
Additional resources: [LightmapParameters.antiAliasingSamples](LightmapParameters-antiAliasingSamples.md).

### Properties

| Property | Description |
| --- | --- |
| [SSAA1](LightmapParameters.AntiAliasingSamples.SSAA1.md) | Disables supersampling. This results in a faster but lower-quality bake. |
| [SSAA4](LightmapParameters.AntiAliasingSamples.SSAA4.md) | Supersamples each texel by a factor of 4. This results in a 4 times larger G-buffer size. |
| [SSAA16](LightmapParameters.AntiAliasingSamples.SSAA16.md) | Supersamples each texel by a factor of 16. This results in a 16 times larger G-buffer size. |
