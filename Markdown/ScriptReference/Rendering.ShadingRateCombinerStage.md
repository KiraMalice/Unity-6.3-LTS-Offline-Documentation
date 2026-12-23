---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadingRateCombinerStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadingRateCombinerStage.html"
source_sha256: d3a013fdcd3f77dd37df45d16c5945aa7b0ace2696e42ba16a9a767094b24221
---

# ShadingRateCombinerStage

enumeration

## Declaration

```csharp

```

### Description

Constants that specify the shading rate combiner stage.

The various sources of shading rate are resolved using multiple combiners. This enum represent which stage a specific combiner is applied.  
  
Additional resources: [CommandBuffer.SetShadingRateCombiner](Rendering.CommandBuffer.SetShadingRateCombiner.md), [ShadingRateCombiner](Rendering.ShadingRateCombiner.md), [ShadingRateInfo.supportsPerImageTile](Rendering.ShadingRateInfo-supportsPerImageTile.md).

### Properties

| Property | Description |
| --- | --- |
| [Primitive](Rendering.ShadingRateCombinerStage.Primitive.md) | Primitive stage. |
| [Fragment](Rendering.ShadingRateCombinerStage.Fragment.md) | Pre-rasterization stage. |
