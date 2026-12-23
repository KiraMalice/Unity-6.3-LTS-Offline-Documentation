---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubPassFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubPassFlags.html"
source_sha256: ec5094bbb661a0f7e64ba80d1db6e3b184ae16067072b20af3b584563e33e17b
---

# SubPassFlags

enumeration

## Declaration

```csharp

```

### Description

Flags to indicate specialized native subpass behaviour.

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.SubPassFlags.None.md) | Default flags. |
| [ReadOnlyDepth](Rendering.SubPassFlags.ReadOnlyDepth.md) | The depth attachment is read-only in this sub pass. Some renderers require this in order to be able to use the depth attachment as input. |
| [ReadOnlyStencil](Rendering.SubPassFlags.ReadOnlyStencil.md) | Both depth and stencil attachments are read-only in this sub pass. Some renderers require this in order to be able to use the depth and stencil attachments as inputs. |
| [ReadOnlyDepthStencil](Rendering.SubPassFlags.ReadOnlyDepthStencil.md) | The stencil attachment is read-only in this sub pass. Some renderers require this in order to be able to use the stencil attachment as input. |
| [UseShadingRateImage](Rendering.SubPassFlags.UseShadingRateImage.md) | This sub pass has a shading rate image attachment. |
| [TileProperties](Rendering.SubPassFlags.TileProperties.md) | Frame buffer tile properties of this sub pass could potentially be used for performance gains on some platforms. |
| [MultiviewRenderRegionsCompatible](Rendering.SubPassFlags.MultiviewRenderRegionsCompatible.md) | This sub pass is compatible with Multiview Render Regions. |
