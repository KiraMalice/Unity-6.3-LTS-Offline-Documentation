---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DepthTextureMode.DepthNormals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DepthTextureMode.DepthNormals.html"
source_sha256: b78960f702ecef94e050ecca5493f9525c447e383ca422f95398e9b094facc97
---

# [DepthTextureMode](DepthTextureMode.md).DepthNormals

## Declaration

```csharp

```

### Description

Generate a depth + normals texture.

Will generate a screen-space depth and view space normals texture as seen from this camera.
Texture will be in [RenderTextureFormat.ARGB32](RenderTextureFormat.ARGB32.md) format and will be set as `_CameraDepthNormalsTexture`
global shader property. Depth and normals will be specially encoded, see [Camera Depth Texture](../Manual/SL-CameraDepthTexture.md) page for details.  
  
Additional resources: [Using camera's depth textures](../Manual/SL-CameraDepthTexture.md), [Camera.depthTextureMode](Camera-depthTextureMode.md).
