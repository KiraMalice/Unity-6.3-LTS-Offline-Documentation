---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/TextureStreaming-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/TextureStreaming-introduction.html"
source_sha256: 39a6665d05c34b7a1416acef45592c5ec2cde5a67c7e7440a39493b83e21252b
---

# Introduction to mipmap streaming

Use mipmap streaming to limit the size of textures in GPU memory.

## How mipmap streaming works

For each texture in the camera view, Unity automatically calculates and loads mipmap levels only up to a specific level, instead of loading all of them. This means that Unity only transfers some mipmap levels per texture from disk to the CPU and the GPU.

Unity calculates which mipmap levels to load from the meshes that display a texture, their UV layouts, and each camera’s position and settings. It gets these meshes from [Mesh Filter](class-MeshFilter.md) or [Skinned Mesh Renderer](class-SkinnedMeshRenderer.md) components, so only objects with one of these components contribute to this calculation. When a texture appears on multiple objects at once, Unity loads the highest resolution that any of those objects needs.

If the textures Unity needs don’t all fit within the memory limit you set, Unity loads lower-resolution mipmap levels for some of the textures. If there is spare memory within the limit, Unity keeps higher-resolution mipmap levels loaded, so a texture might remain loaded at a higher resolution than the current view needs. For more information about setting a memory limit, refer to [Configure mipmap streaming](TextureStreaming-configure.md).

## Limitations

- Unity doesn’t support mipmap streaming on [terrain](script-Terrain.md) textures, because Unity needs the highest resolution mipmap levels at all times.
- Unity doesn’t support mipmap streaming with texture arrays, cubemap arrays, or 3D textures.
- If you render a texture without a [Mesh Filter](class-MeshFilter.md) or [Skinned Mesh Renderer](class-SkinnedMeshRenderer.md) — for example, with an API such as [Graphics.DrawMeshNow](../ScriptReference/Graphics.DrawMeshNow.md), or through an object listed as [unsupported](TextureStreaming-use.md#unsupported) — Unity doesn’t have the information it needs to calculate a mipmap level, so it loads the lowest-resolution mipmap level your quality settings allow. To control the level, [override the mipmap level manually](TextureStreaming-override-mipmap-level.md#use-the-api), or disable mipmap streaming on the texture.
- Unity might not be able to calculate the correct mipmap level for textures that don’t use the special `_ST` property for texture tiling and offset. For more information about the `_ST` property, refer to [Accessing shader properties in Cg/HLSL](SL-PropertiesInPrograms.md).
