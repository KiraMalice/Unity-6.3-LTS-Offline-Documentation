---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderStateMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderStateMask.html"
source_sha256: c407ec55095ddff787b702614fcb0b05a7212b08784a0b40418ccdfe32ff77d8
---

# RenderStateMask

enumeration

## Declaration

```csharp

```

### Description

Specifies which parts of the render state that is overriden.

In order to override multiple parts of the render state, the desired values should be logically OR'd together.  
  
Additional resources: [RenderStateBlock](Rendering.RenderStateBlock.md).

### Properties

| Property | Description |
| --- | --- |
| [Nothing](Rendering.RenderStateMask.Nothing.md) | No render states are overridden. |
| [Blend](Rendering.RenderStateMask.Blend.md) | When set, the blend state is overridden. |
| [Raster](Rendering.RenderStateMask.Raster.md) | When set, the raster state is overridden. |
| [Depth](Rendering.RenderStateMask.Depth.md) | When set, the depth state is overridden. |
| [Stencil](Rendering.RenderStateMask.Stencil.md) | When set, the stencil state and reference value is overridden. |
| [Everything](Rendering.RenderStateMask.Everything.md) | When set, all render states are overridden. |
