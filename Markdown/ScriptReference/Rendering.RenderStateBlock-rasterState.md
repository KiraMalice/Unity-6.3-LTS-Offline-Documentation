---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderStateBlock-rasterState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderStateBlock-rasterState.html"
source_sha256: 96587d3515da7738675c84486ccd2b8097c6419caa1247e5c089e0c0c4a58f3c
---

# [RenderStateBlock](Rendering.RenderStateBlock.md).rasterState

## Declaration

```csharp
public Rendering.RasterState rasterState;
```

### Description

Specifies the new raster state.

Unity applies these values to the GPU's render state if [RenderStateBlock.mask](Rendering.RenderStateBlock-mask.md) includes a value of [RenderStateMask.Raster](Rendering.RenderStateMask.Raster.md).  
  
The default value is [RasterState.defaultValue](Rendering.RasterState-defaultValue.md).
