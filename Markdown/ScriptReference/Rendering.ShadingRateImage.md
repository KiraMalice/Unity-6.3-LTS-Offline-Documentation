---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadingRateImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadingRateImage.html"
source_sha256: 333f9de2edc4afe4507c7a6b013e92386114a50bf56a873ca04e431a27f8d211
---

# ShadingRateImage

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Encapsulate the informations and capabilities related to variable rate shading images.

To accommodate various graphic APIs, post-process configurations, and XR support, shading rate images need both an image and its vertically flipped version. While some combinations directly use the image, others require a flipped version. To simplify development, Unity combines both. The resolution of shading rate images is stored in tiles and is platform-dependent. Functions that need to be aware of the resolution specify how they handle conversion between tiles and pixels.
Additional resources: [CommandBuffer.SetShadingRateImage](Rendering.CommandBuffer.SetShadingRateImage.md), [ShadingRateInfo.supportsPerImageTile](Rendering.ShadingRateInfo-supportsPerImageTile.md).

### Static Methods

| Method | Description |
| --- | --- |
| [AllocFromPixelSize](Rendering.ShadingRateImage.AllocFromPixelSize.md) | Creates a shading rate image. This function performs the conversion from pixel to tile before the allocation. |
| [GetAllocTileSize](Rendering.ShadingRateImage.GetAllocTileSize.md) | Returns the tile size based on the given pixel size. |
| [GetRenderTextureDescriptor](Rendering.ShadingRateImage.GetRenderTextureDescriptor.md) | Utility function to create a RenderTextureDescriptor compatible with a shading rate image. This function does not perform the conversion from pixel to tile. |
