---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState-invertProjection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState-invertProjection.html"
source_sha256: 0a6dc1817c3e65c94b6b9b16afed9392922b487b7d0dbca9bd003a911c33b0d9
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection.GraphicsState](Experimental.Rendering.GraphicsStateCollection.GraphicsState.md).invertProjection

## Declaration

```csharp
public bool invertProjection;
```

### Description

Flag indicating if the projection matrix is inverted in this rendering configuration.

The projection matrix may be inverted if the render texture in use was created with the [RenderTextureCreationFlags.AllowVerticalFlip](RenderTextureCreationFlags.AllowVerticalFlip.md) flag.
