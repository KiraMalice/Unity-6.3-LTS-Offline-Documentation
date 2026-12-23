---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/shader-NormalDiffuseDetail.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/shader-NormalDiffuseDetail.html"
source_sha256: 5512ce5e524d8cf321af34cbf8b2805f2c9d76b63f3e8d15e9033a5528c01932
---

# Diffuse Detail

**Note.** Unity 5 introduced the [Standard Shader](shader-StandardShader.md) which replaces this shader.

![Diffuse Detail shader.](../../uploads/Shaders/Shader-NormalDiffuseDetail.jpg)


Diffuse Detail shader.

## Diffuse Detail Properties

This shader is a version of the regular Diffuse shader with additional data. It allows you to define a second “Detail” texture that will gradually appear as the camera gets closer to it. It can be used on terrain, for example. You can use a base low-resolution texture and stretch it over the entire terrain. When the camera gets close the low-resolution texture will get blurry, and we don’t want that. To avoid this effect, create a generic Detail texture that will be tiled over the terrain. This way, when the camera gets close, the additional details appear and the blurry effect is avoided.

The Detail texture is put “on top” of the base texture. Darker colors in the detail texture will darken the main texture and lighter colors will brighten it. Detail texture are usually gray-ish.

## Performance

This shader is pixel-lit, and approximately equivalent to the Diffuse shader. It is marginally more expensive due to additional texture.

NormalDiffuseDetail
