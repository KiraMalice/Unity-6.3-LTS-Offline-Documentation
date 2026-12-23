---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SynchronisationStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SynchronisationStage.html"
source_sha256: 8540c5487c13a6654fdccd38a2e2efbb315c9b7d5a2ba93e5e84d0da1835694c
---

# SynchronisationStage

enumeration

## Declaration

```csharp

```

### Description

The stages of the draw call processing on the GPU.

Use `SynchronisationStage` to wait for a draw call stage to complete, for example when you create a [GraphicsFence](Rendering.GraphicsFence.md).

### Properties

| Property | Description |
| --- | --- |
| [VertexProcessing](Rendering.SynchronisationStage.VertexProcessing.md) | The stage where the GPU processes vertices. |
| [PixelProcessing](Rendering.SynchronisationStage.PixelProcessing.md) | The stage where the GPU creates and shades fragments. |
