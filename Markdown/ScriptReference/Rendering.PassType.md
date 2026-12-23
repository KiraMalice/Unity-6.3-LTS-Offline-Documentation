---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PassType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PassType.html"
source_sha256: 52b9221dd9afcad0358fa34e11f2441883a0f91fb4a520aabff274847b5f2321
---

# PassType

enumeration

## Declaration

```csharp

```

### Description

Shader pass type for Unity's lighting pipeline.

This corresponds to "LightMode" tag in the shader pass, see [Pass tags](../Manual/SL-PassTags.md).

### Properties

| Property | Description |
| --- | --- |
| [Normal](Rendering.PassType.Normal.md) | Regular shader pass that does not interact with lighting. |
| [Vertex](Rendering.PassType.Vertex.md) | Legacy vertex-lit shader pass. |
| [VertexLM](Rendering.PassType.VertexLM.md) | Legacy vertex-lit shader pass, with mobile lightmaps. |
| [ForwardBase](Rendering.PassType.ForwardBase.md) | Forward rendering base pass. |
| [ForwardAdd](Rendering.PassType.ForwardAdd.md) | Forward rendering additive pixel light pass. |
| [ShadowCaster](Rendering.PassType.ShadowCaster.md) | Shadow caster & depth texure shader pass. |
| [Deferred](Rendering.PassType.Deferred.md) | Deferred Shading shader pass. |
| [Meta](Rendering.PassType.Meta.md) | Shader pass used to generate the albedo and emissive values used as input to lightmapping. |
| [MotionVectors](Rendering.PassType.MotionVectors.md) | Motion vector render pass. |
| [ScriptableRenderPipeline](Rendering.PassType.ScriptableRenderPipeline.md) | Custom scriptable pipeline. |
| [ScriptableRenderPipelineDefaultUnlit](Rendering.PassType.ScriptableRenderPipelineDefaultUnlit.md) | Custom scriptable pipeline when lightmode is set to default unlit or no light mode is set. |
| [GrabPass](Rendering.PassType.GrabPass.md) | Grab Pass. Use this when you want to detect the type of the Grab Pass compared to other passes using the Normal type. Otherwise use Normal. |
