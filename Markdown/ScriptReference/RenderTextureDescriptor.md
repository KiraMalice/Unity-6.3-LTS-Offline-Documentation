---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor.html"
source_sha256: e8be8072962899424f7087adc5d45ebd1a2d6878f7e81ecffcb853845232fe20
---

# RenderTextureDescriptor

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This struct contains all the information required to create a RenderTexture. It can be copied, cached, and reused to easily create RenderTextures that all share the same properties. Avoid using the default constructor as it does not initialize some flags with the recommended values.

### Properties

| Property | Description |
| --- | --- |
| [autoGenerateMips](RenderTextureDescriptor-autoGenerateMips.md) | Mipmap levels are generated automatically when this flag is set. |
| [bindMS](RenderTextureDescriptor-bindMS.md) | If true and msaaSamples is greater than 1, the render texture will not be resolved by default. Use this if the render texture needs to be bound as a multisampled texture in a shader. |
| [colorFormat](RenderTextureDescriptor-colorFormat.md) | The format of the RenderTarget is expressed as a RenderTextureFormat. Internally, this format is stored as a GraphicsFormat compatible with the current system (see SystemInfo.GetCompatibleFormat). Therefore, if you set a format and immediately get it again, it may return a different result from the one just set. |
| [depthBufferBits](RenderTextureDescriptor-depthBufferBits.md) | The precision of the render texture's depth buffer in bits (0, 16, 24 and 32 are supported). |
| [depthStencilFormat](RenderTextureDescriptor-depthStencilFormat.md) | The desired format of the depth/stencil buffer. |
| [dimension](RenderTextureDescriptor-dimension.md) | Dimensionality (type) of the render texture.Additional resources: RenderTexture.dimension. |
| [enableRandomWrite](RenderTextureDescriptor-enableRandomWrite.md) | Enable random access write into this render texture on Shader Model 5.0 level shaders.Additional resources: RenderTexture.enableRandomWrite. |
| [enableShadingRate](RenderTextureDescriptor-enableShadingRate.md) | Make this render texture usable as a shading rate image. |
| [flags](RenderTextureDescriptor-flags.md) | A set of RenderTextureCreationFlags that control how the texture is created. |
| [graphicsFormat](RenderTextureDescriptor-graphicsFormat.md) | The color format for the RenderTexture. You can set this format to None to achieve depth-only rendering. |
| [height](RenderTextureDescriptor-height.md) | The height of the render texture in pixels. |
| [memoryless](RenderTextureDescriptor-memoryless.md) | The render texture memoryless mode property. |
| [mipCount](RenderTextureDescriptor-mipCount.md) | User-defined mipmap count. |
| [msaaSamples](RenderTextureDescriptor-msaaSamples.md) | The multisample antialiasing level for the RenderTexture.Additional resources: RenderTexture.antiAliasing. |
| [shadowSamplingMode](RenderTextureDescriptor-shadowSamplingMode.md) | Determines how the RenderTexture is sampled if it is used as a shadow map.Additional resources: ShadowSamplingMode for more details. |
| [sRGB](RenderTextureDescriptor-sRGB.md) | This flag causes the render texture uses sRGB read/write conversions. |
| [stencilFormat](RenderTextureDescriptor-stencilFormat.md) | The format of the stencil data that you can encapsulate within a RenderTexture.Specifying this property creates a stencil element for the RenderTexture and sets its format. This allows for stencil data to be bound as a Texture to all shader types for the platforms that support it. This property does not specify the format of the stencil buffer, which is constrained by the depth buffer format specified in RenderTexture.depth.Currently, most platforms only support R8\_UInt (DirectX11, DirectX12). |
| [useDynamicScale](RenderTextureDescriptor-useDynamicScale.md) | Set to true to enable dynamic resolution scaling on this render texture. Mutually exclusive with RenderTextureDescriptor.useDynamicScaleExplicitAdditional resources: RenderTexture.useDynamicScale. |
| [useDynamicScaleExplicit](RenderTextureDescriptor-useDynamicScaleExplicit.md) | Set to true to enable dynamic resolution scaling on this render texture and control when this scaling happens. Mutually exclusive with RenderTextureDescriptor.useDynamicScaleAdditional resources: RenderTexture.useDynamicScaleExplicit. |
| [useMipMap](RenderTextureDescriptor-useMipMap.md) | Render texture has mipmaps when this flag is set.Additional resources: RenderTexture.useMipMap. |
| [volumeDepth](RenderTextureDescriptor-volumeDepth.md) | Volume extent of a 3D render texture. |
| [vrUsage](RenderTextureDescriptor-vrUsage.md) | If this RenderTexture is a VR eye texture used in stereoscopic rendering, this property decides what special rendering occurs, if any. Instead of setting this manually, use the value returned by eyeTextureDesc or other VR functions returning a RenderTextureDescriptor. |
| [width](RenderTextureDescriptor-width.md) | The width of the render texture in pixels. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RenderTextureDescriptor](RenderTextureDescriptor-ctor.md) | Create a RenderTextureDescriptor with default values, or a certain width, height, and format. |
