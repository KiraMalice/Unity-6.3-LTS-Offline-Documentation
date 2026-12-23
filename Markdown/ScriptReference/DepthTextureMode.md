---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DepthTextureMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DepthTextureMode.html"
source_sha256: 210ba3ef865d3128ba20b73653367f962d8c2f3c1332f64d262c6891750e6c7b
---

# DepthTextureMode

enumeration

## Declaration

```csharp

```

### Description

Depth texture generation mode for [Camera](Camera.md).

The flags can be combined, so you can set a Camera to generate any combination of: Depth, Depth+Normals, and MotionVector textures if needed.  
  
Additional resources: [Using camera's depth textures](../Manual/SL-CameraDepthTexture.md), [Camera.depthTextureMode](Camera-depthTextureMode.md).

### Properties

| Property | Description |
| --- | --- |
| [None](DepthTextureMode.None.md) | Do not generate depth texture (Default). |
| [Depth](DepthTextureMode.Depth.md) | Generate a depth texture. |
| [DepthNormals](DepthTextureMode.DepthNormals.md) | Generate a depth + normals texture. |
| [MotionVectors](DepthTextureMode.MotionVectors.md) | Specifies whether motion vectors should be rendered (if possible). |
