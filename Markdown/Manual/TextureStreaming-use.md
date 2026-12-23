---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/TextureStreaming-use.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/TextureStreaming-use.html"
source_sha256: a330142718c1a922a8e9f804b8d74fd11caf1c600f03799bd91c206ed044a481
---

# Enable mipmap streaming

To enable mipmap streaming, follow these steps:

1. Go to **Edit** > **Project Settings** > **Quality**.
2. In the **Textures** section, enable **Mipmap Streaming**.

By default, this enables mipmap streaming for all the cameras in your project.

In the Editor, mipmap streaming is active in both Edit mode and Play mode by default. For more information about configuring mipmap streaming in the Editor, refer to [Editor settings](class-EditorManager.md)

## Make a texture work with mipmap streaming

Follow these steps:

1. Select a texture asset in the **Project** window.
2. In the **Texture Import Settings** window, select **Advanced** to open advanced settings.
3. Ensure that **Generate Mipmap** is enabled.
4. Enable **Stream Mipmap Levels**.

If you build your project for Android, you must also follow these steps:

1. Open the [**Build Profiles**](build-profiles.md) window.
2. Set **Compression Method** to **LZ4** or **LZ4HC**.

### Lightmaps

To enable mipmap streaming for lightmaps, follow these steps:

1. Go to **Edit** > **Project Settings** > **Player**.
2. In the **Other Settings** section, enable **Lightmap Streaming**.

You can edit the mipmap streaming settings of the lightmap assets in the same way that you can edit settings of any other texture, but they reset to their default values when Unity regenerates the lightmaps. To solve this, you can tell Unity to apply these values when it generates the lightmaps. Use the **Lightmap Streaming Enabled** and **Streaming Priority** in the [Player settings window](class-PlayerSettings.md).

### Custom meshes

If you create a custom mesh in a Unity script, Unity doesn’t automatically calculate the UV density of the mesh. This means Unity loads the wrong mipmap levels.

To prevent this, do either of the following:

- Use the [Mesh.RecalculateUVDistributionMetrics](../ScriptReference/Mesh.RecalculateUVDistributionMetrics.md) API to manually calculate the UV density of the mesh after you create it.
- [Import the mesh as a model file](ImportingModelFiles.md) instead.

### Unsupported objects

Unity can’t automatically calculate the correct mipmap level for textures on some objects, because it can’t get the mesh and UV data it needs from them. This includes objects such as:

- [Decals](visual-effects-decals.md) textures.
- [Reflection Probe](ReflectionProbes.md) textures, because they use mipmap levels to store lookup tables for material roughness.
- Sprites, which use a [Sprite Renderer](sprite/renderer/sprite-renderer-reference.md) component.
- Objects rendered with Entities Graphics.
- Objects that generate their geometry procedurally at runtime, such as [Particle Systems](class-ParticleSystem.md), [Visual Effects](class-VisualEffect.md), [Line Renderers](class-LineRenderer.md), and [Trail Renderers](class-TrailRenderer.md).
- Shaders that use UV texture coordinates in a channel other than [Mesh.uv](../ScriptReference/Mesh-uv.md) (also called UV0).
- Shaders that change texture coordinates other than scale and translation.

For these objects, set the mipmap level manually. If you don’t do this, Unity uses low-resolution mipmap levels, which might display as blurry depending on the distance from the camera. Refer to [Override the mipmap level of a texture](TextureStreaming-override-mipmap-level.md#use-the-api).

## Additional resources

- [Texture2D.streamingMipmaps](../ScriptReference/Texture2D-streamingMipmaps.md)
- [SystemInfo.supportsMipStreaming](../ScriptReference/SystemInfo-supportsMipStreaming.md)
