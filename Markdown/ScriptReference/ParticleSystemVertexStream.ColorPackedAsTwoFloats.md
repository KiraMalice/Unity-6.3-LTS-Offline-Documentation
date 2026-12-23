---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemVertexStream.ColorPackedAsTwoFloats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemVertexStream.ColorPackedAsTwoFloats.html"
source_sha256: 5c906772afdc67ee5f4ed11744007db6d22a1872cec2efa092d774644339c632
---

# [ParticleSystemVertexStream](ParticleSystemVertexStream.md).ColorPackedAsTwoFloats

## Declaration

```csharp

```

### Description

The color of each particle, packed in a special format to allow decoding on GPUs that do not support bit-packing operations.

To unpack the color, use the following code: `float4 color = float4(floor(colorPacked.x) / 255, frac(colorPacked.x) / 0.999, floor(colorPacked.y) / 255, frac(colorPacked.y) / 0.999);`.
