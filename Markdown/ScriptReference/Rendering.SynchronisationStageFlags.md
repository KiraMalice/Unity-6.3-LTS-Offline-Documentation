---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SynchronisationStageFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SynchronisationStageFlags.html"
source_sha256: 0b46ef23de49669c48c26b4a108444ce0130e165f7b2838ffa543d1df7130596
---

# SynchronisationStageFlags

enumeration

## Declaration

```csharp

```

### Description

Describes the various stages of GPU processing against which the GraphicsFence can be set and waited against.

The enum values can be combined; for example, a GraphicsFence created with SynchronisationStageFlags.VertexProcessing | SynchronisationStageFlags.ComputeProcessing flags would complete once all previous draw calls have completed their vertex shaders and all previous compute shader dispatches have completed.

### Properties

| Property | Description |
| --- | --- |
| [VertexProcessing](Rendering.SynchronisationStageFlags.VertexProcessing.md) | All aspects of vertex processing in the GPU. |
| [PixelProcessing](Rendering.SynchronisationStageFlags.PixelProcessing.md) | All aspects of pixel processing in the GPU. |
| [ComputeProcessing](Rendering.SynchronisationStageFlags.ComputeProcessing.md) | All compute shader dispatch operations. |
| [AllGPUOperations](Rendering.SynchronisationStageFlags.AllGPUOperations.md) | All previous GPU operations (vertex, pixel and compute). |
