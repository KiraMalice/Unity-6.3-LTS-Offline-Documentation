---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RasterState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RasterState.html"
source_sha256: f4594123aedb5dd69eb74e199360b5ef8ee79901dd187f49366cb8d722761dcd
---

# RasterState

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Values for the raster state.

Use this with [RenderStateBlock](Rendering.RenderStateBlock.md) and ScriptableRenderContext.DrawRenderers to override the GPU's render state.  
  
Corresponds to the `Conservative`, `Cull`, `ZClip`, and `Offset` commands in [ShaderLab](../Manual/SL-Reference.md).  
  
Additional resources: [RenderStateBlock](Rendering.RenderStateBlock.md), [[ScriptableRenderContext.DrawRenderers], [ShaderLab command: Stencil](../Manual/SL-Stencil.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultValue](Rendering.RasterState-defaultValue.md) | Default values for the raster state. |

### Properties

| Property | Description |
| --- | --- |
| [conservative](Rendering.RasterState-conservative.md) | Enables conservative rasterization. Before using check for support via SystemInfo.supportsConservativeRaster property. |
| [cullingMode](Rendering.RasterState-cullingMode.md) | Controls which sides of polygons should be culled (not drawn). |
| [depthClip](Rendering.RasterState-depthClip.md) | Enable clipping based on depth. |
| [offsetFactor](Rendering.RasterState-offsetFactor.md) | Scales the maximum Z slope in the GPU's depth bias setting. |
| [offsetUnits](Rendering.RasterState-offsetUnits.md) | Scales the minimum resolvable depth buffer value in the GPU's depth bias setting. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RasterState](Rendering.RasterState-ctor.md) | Creates a new raster state with the given values. |
