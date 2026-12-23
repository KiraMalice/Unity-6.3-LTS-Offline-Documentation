---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState.html"
source_sha256: db241014ad5e8aa1fec39318d9c7c0375a4880f19329a33f48ec2c440f121fae
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# GraphicsState

struct in
UnityEngine.Experimental.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A graphics state identifies a specific rendering configuration.

Modern graphics APIs (i.e. Metal, D3D12, Vulkan) use both the active shader variant and rendering configuration to create the accurate GPU representation of a shader.

### Properties

| Property | Description |
| --- | --- |
| [attachments](Experimental.Rendering.GraphicsStateCollection.GraphicsState-attachments.md) | Array of color attachments used in this rendering configuration. |
| [baseShadingRate](Experimental.Rendering.GraphicsStateCollection.GraphicsState-baseShadingRate.md) | The pipeline fragment shading rate. |
| [depthAttachmentIndex](Experimental.Rendering.GraphicsStateCollection.GraphicsState-depthAttachmentIndex.md) | The index of the attachment to be used as the depth/stencil buffer for this rendering configuration. |
| [depthBias](Experimental.Rendering.GraphicsStateCollection.GraphicsState-depthBias.md) | The global depth bias value for this rendering configuration. |
| [forceCullMode](Experimental.Rendering.GraphicsStateCollection.GraphicsState-forceCullMode.md) | The forced cull mode in this rendering configuration. |
| [hasEyeTexture](Experimental.Rendering.GraphicsStateCollection.GraphicsState-hasEyeTexture.md) | Flag indicating that a VR eye texture is being rendered to in this rendering configuration. |
| [invertCulling](Experimental.Rendering.GraphicsStateCollection.GraphicsState-invertCulling.md) | Flag indicating if backface culling is inverted in this rendering configuration. |
| [invertProjection](Experimental.Rendering.GraphicsStateCollection.GraphicsState-invertProjection.md) | Flag indicating if the projection matrix is inverted in this rendering configuration. |
| [multiviewCount](Experimental.Rendering.GraphicsStateCollection.GraphicsState-multiviewCount.md) | The number of VR views used in this rendering configuration. |
| [negativeScale](Experimental.Rendering.GraphicsStateCollection.GraphicsState-negativeScale.md) | Flag indicating if the mesh has inverted scale in this rendering configuration. |
| [renderState](Experimental.Rendering.GraphicsStateCollection.GraphicsState-renderState.md) | The render state used in this rendering configuration. See: SetRenderStateData. |
| [sampleCount](Experimental.Rendering.GraphicsStateCollection.GraphicsState-sampleCount.md) | The number of samples per pixel in this rendering configuration. |
| [shadingRateCombinerFragment](Experimental.Rendering.GraphicsStateCollection.GraphicsState-shadingRateCombinerFragment.md) | The second combiner operation between the result of the first combiner operation and the attachment's shading rate. |
| [shadingRateCombinerPrimitive](Experimental.Rendering.GraphicsStateCollection.GraphicsState-shadingRateCombinerPrimitive.md) | The first combiner operation between the pipeline fragment shading rate and the primitive fragment shading rate. |
| [shadingRateIndex](Experimental.Rendering.GraphicsStateCollection.GraphicsState-shadingRateIndex.md) | The index of the attachment to be used as the shading rate image for this rendering configuration |
| [slopeDepthBias](Experimental.Rendering.GraphicsStateCollection.GraphicsState-slopeDepthBias.md) | The global slope depth bias value for this rendering configuration. |
| [subPasses](Experimental.Rendering.GraphicsStateCollection.GraphicsState-subPasses.md) | Array containing information of each subpass. |
| [subPassIndex](Experimental.Rendering.GraphicsStateCollection.GraphicsState-subPassIndex.md) | Index of the active subpass in this rendering configuration. |
| [topology](Experimental.Rendering.GraphicsStateCollection.GraphicsState-topology.md) | The topology of the Mesh, e.g: Triangles, Lines, Quads, Points, etc. used in this rendering configuration. |
| [vertexAttributes](Experimental.Rendering.GraphicsStateCollection.GraphicsState-vertexAttributes.md) | Array containing information of vertex attributes. |
| [wireframe](Experimental.Rendering.GraphicsStateCollection.GraphicsState-wireframe.md) | Is wireframe mode enabled for this rendering configuration. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetMeshData](Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetMeshData.md) | Sets the relevant graphics state fields according to data from the provided submesh and renderer. |
| [SetRenderPassData](Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetRenderPassData.md) | Sets the relevant graphics state fields according to the provided render pass data. |
| [SetRenderStateData](Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetRenderStateData.md) | Sets the render state fields in this graphics state according to the provided shader and pass identifier. |
