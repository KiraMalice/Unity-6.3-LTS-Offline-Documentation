---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/gamma-color-space.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/gamma-color-space.html"
source_sha256: f0270b48c5a9ac41d6a959b3a1fdce037cbf2677ffdd9d73e6e7480022188ea1
---

# Gamma color space

While a linear workflow ensures more precise rendering, sometimes you may want a gamma workflow (for example, on some platforms the hardware only supports the gamma format).

For information on how to set the color space of your project, refer to [Set a project’s color space](set-project-color-space.md).

Unity uses the gamma color space for color calculations, and keeps imported textures in the gamma color space. Unity also makes sure shaders keep textures in gamma color space, calculate in gamma color space, and write to a framebuffer that doesn’t reapply gamma correction.

[Texture Import Settings](class-TextureImporter.md) might show textures as being in linear format, because this avoids shaders recognising the textures as being in gamma color space and automatically removing the gamma correction.

**Note**: You can choose to bypass sRGB sampling in **Color Space: Gamma** mode. For more information on how to do this, refer to [Disable sRGB sampling for a texture](disable-srgb-sampling-textures.md).
