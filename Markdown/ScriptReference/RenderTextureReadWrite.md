---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureReadWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureReadWrite.html"
source_sha256: 4f93eb4afa8e784e391b565da55239d78186c4935abb8de154a17e8af8d690bf
---

# RenderTextureReadWrite

enumeration

## Declaration

```csharp

```

### Description

Color space conversion mode of a [RenderTexture](RenderTexture.md).

When using Gamma [color space](../Manual/LinearLighting.md), no conversions are done of any kind, and this setting is not used.  
  
When Linear color space is used, then by default non-HDR render textures are considered
to contain sRGB data (i.e. "regular colors"), and fragment shaders are considered to output linear color values.
So by default the fragment shader color value is converted into sRGB when rendering into a texture;
and when sampling the texture in the shader the sRGB colors are converted into linear values.
This is the [sRGB](RenderTextureReadWrite-sRGB.md) read-write mode; and the [Default](RenderTextureReadWrite.Default.md) mode matches that when linear color space is used.
When this mode is set on a render texture, [RenderTexture.sRGB](RenderTexture-sRGB.md) will return true.  
  
However, if your render texture will contain non-color data (normals, velocities, other custom values)
then you don't want Linear<->sRGB conversions to happen. This is the [Linear](RenderTextureReadWrite.Linear.md) read-write mode.
When this mode is set on a render texture, [RenderTexture.sRGB](RenderTexture-sRGB.md) will return false.  
  
Note that some [render texture formats](RenderTextureFormat.md) are always considered to contain "linear" data
and no sRGB conversions are ever performed on them, no matter what is the read-write setting. This is true
for all "HDR" (floating point) formats, and other formats like Depth or Shadowmap.  
  
Additional resources: [Linear Color Space](../Manual/LinearLighting.md), [RenderTexture.sRGB](RenderTexture-sRGB.md), [PlayerSettings.colorSpace](PlayerSettings-colorSpace.md), [GL.sRGBWrite](GL-sRGBWrite.md).

### Properties

| Property | Description |
| --- | --- |
| [Default](RenderTextureReadWrite.Default.md) | Default color space conversion based on project settings. |
| [Linear](RenderTextureReadWrite.Linear.md) | Render texture contains linear (non-color) data; don't perform color conversions on it. |
| [sRGB](RenderTextureReadWrite-sRGB.md) | Render texture contains sRGB (color) data, perform Linear<->sRGB conversions on it. |
