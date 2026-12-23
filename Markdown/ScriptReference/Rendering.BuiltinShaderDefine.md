---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinShaderDefine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinShaderDefine.html"
source_sha256: 2933f6b394c762ba4af5e192201ff1b849e204353b59067c8c19702d06e0a2f6
---

# BuiltinShaderDefine

enumeration

## Declaration

```csharp

```

### Description

Defines set by editor when compiling shaders, based on the target platform and [GraphicsTier](Rendering.GraphicsTier.md).

These defines reflect the availability of platform-specific features (such as [BuiltinShaderDefine.UNITY\_ASTC\_NORMALMAP\_ENCODING](Rendering.BuiltinShaderDefine.UNITY_ASTC_NORMALMAP_ENCODING.md)) and current graphics APIs (such as [BuiltinShaderDefine.SHADER\_API\_DESKTOP](Rendering.BuiltinShaderDefine.SHADER_API_DESKTOP.md)).  
  
The `BuiltinShaderDefine`s of a given variant are made available for [scriptable shader stripping](../Manual/shader-variant-stripping.md) via [PlatformKeywordSet](Rendering.PlatformKeywordSet.md).  
  
Additional resources: [GraphicsSettings.HasShaderDefine](Rendering.GraphicsSettings.HasShaderDefine.md).

```csharp
using UnityEditor;
using UnityEditor.Rendering;
using UnityEngine;
using UnityEngine.Rendering;

// Adds a new Editor menu item called Example. Select Example > PrintLightModeTagExample
// from the Editor menu to print all shader defines Unity adds when compiling a shader
// for the current build target and the Vulkan API.
public class PrintBuiltInDefines
{
    public const ShaderCompilerPlatform kTargetPlatform = ShaderCompilerPlatform.Vulkan;

    [MenuItem("Example/Print built-in defines")]
    public static void Print()
    {
        // Get current build target
        BuildTarget currentBuildTarget = EditorUserBuildSettings.activeBuildTarget;
        
        // Collect defines from the build target and platform
        BuiltinShaderDefine[] defines = ShaderUtil.GetShaderPlatformKeywordsForBuildTarget(kTargetPlatform, currentBuildTarget);

        // Print the defines
        string definesAsString = string.Join(' ', defines);
        string message = $"Built-in defines for compiler platform {kTargetPlatform} and active build target ({currentBuildTarget}): {definesAsString}";
        Debug.Log(message);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [UNITY\_NO\_DXT5nm](Rendering.BuiltinShaderDefine.UNITY_NO_DXT5nm.md) | UNITY\_NO\_DXT5nm is set when compiling shader for platform that do not support DXT5NM, meaning that normal maps will be encoded in RGB instead. |
| [UNITY\_NO\_RGBM](Rendering.BuiltinShaderDefine.UNITY_NO_RGBM.md) | UNITY\_NO\_RGBM is set when compiling shader for platform that do not support RGBM, so dLDR will be used instead. |
| [UNITY\_ENABLE\_REFLECTION\_BUFFERS](Rendering.BuiltinShaderDefine.UNITY_ENABLE_REFLECTION_BUFFERS.md) | UNITY\_ENABLE\_REFLECTION\_BUFFERS is set when deferred shading renders reflection probes in deferred mode. With this option set reflections are rendered into a per-pixel buffer. This is similar to the way lights are rendered into a per-pixel buffer. UNITY\_ENABLE\_REFLECTION\_BUFFERS is on by default when using deferred shading, but you can turn it off by setting “No support” for the Deferred Reflections shader option in Graphics Settings. When the setting is off, reflection probes are rendered per-object, similar to the way forward rendering works. |
| [UNITY\_FRAMEBUFFER\_FETCH\_AVAILABLE](Rendering.BuiltinShaderDefine.UNITY_FRAMEBUFFER_FETCH_AVAILABLE.md) | UNITY\_FRAMEBUFFER\_FETCH\_AVAILABLE is set when compiling shaders for platforms where framebuffer fetch is potentially available. |
| [UNITY\_ENABLE\_NATIVE\_SHADOW\_LOOKUPS](Rendering.BuiltinShaderDefine.UNITY_ENABLE_NATIVE_SHADOW_LOOKUPS.md) | UNITY\_ENABLE\_NATIVE\_SHADOW\_LOOKUPS enables use of built-in shadow comparison samplers on OpenGL ES 2.0. |
| [UNITY\_METAL\_SHADOWS\_USE\_POINT\_FILTERING](Rendering.BuiltinShaderDefine.UNITY_METAL_SHADOWS_USE_POINT_FILTERING.md) | UNITY\_METAL\_SHADOWS\_USE\_POINT\_FILTERING is set if shadow sampler should use point filtering on iOS Metal. |
| [UNITY\_NO\_SCREENSPACE\_SHADOWS](Rendering.BuiltinShaderDefine.UNITY_NO_SCREENSPACE_SHADOWS.md) | UNITY\_NO\_SCREENSPACE\_SHADOWS is set when screenspace cascaded shadow maps are disabled. |
| [UNITY\_USE\_DITHER\_MASK\_FOR\_ALPHABLENDED\_SHADOWS](Rendering.BuiltinShaderDefine.UNITY_USE_DITHER_MASK_FOR_ALPHABLENDED_SHADOWS.md) | UNITY\_USE\_DITHER\_MASK\_FOR\_ALPHABLENDED\_SHADOWS is set when Semitransparent Shadows are enabled. |
| [UNITY\_PBS\_USE\_BRDF1](Rendering.BuiltinShaderDefine.UNITY_PBS_USE_BRDF1.md) | UNITY\_PBS\_USE\_BRDF1 is set if Standard Shader BRDF1 should be used. |
| [UNITY\_PBS\_USE\_BRDF2](Rendering.BuiltinShaderDefine.UNITY_PBS_USE_BRDF2.md) | UNITY\_PBS\_USE\_BRDF2 is set if Standard Shader BRDF2 should be used. |
| [UNITY\_PBS\_USE\_BRDF3](Rendering.BuiltinShaderDefine.UNITY_PBS_USE_BRDF3.md) | UNITY\_PBS\_USE\_BRDF3 is set if Standard Shader BRDF3 should be used. |
| [UNITY\_SPECCUBE\_BOX\_PROJECTION](Rendering.BuiltinShaderDefine.UNITY_SPECCUBE_BOX_PROJECTION.md) | UNITY\_SPECCUBE\_BLENDING is set if Reflection Probes Box Projection is enabled. |
| [UNITY\_SPECCUBE\_BLENDING](Rendering.BuiltinShaderDefine.UNITY_SPECCUBE_BLENDING.md) | UNITY\_SPECCUBE\_BLENDING is set if Reflection Probes Blending is enabled. |
| [UNITY\_ENABLE\_DETAIL\_NORMALMAP](Rendering.BuiltinShaderDefine.UNITY_ENABLE_DETAIL_NORMALMAP.md) | UNITY\_ENABLE\_DETAIL\_NORMALMAP is set if Detail Normal Map should be sampled if assigned. |
| [SHADER\_API\_MOBILE](Rendering.BuiltinShaderDefine.SHADER_API_MOBILE.md) | SHADER\_API\_MOBILE is set when compiling shader for mobile platforms. |
| [SHADER\_API\_DESKTOP](Rendering.BuiltinShaderDefine.SHADER_API_DESKTOP.md) | SHADER\_API\_DESKTOP is set when compiling shader for "desktop" platforms. |
| [UNITY\_HARDWARE\_TIER1](Rendering.BuiltinShaderDefine.UNITY_HARDWARE_TIER1.md) | UNITY\_HARDWARE\_TIER1 is set when compiling shaders for GraphicsTier.Tier1. |
| [UNITY\_HARDWARE\_TIER2](Rendering.BuiltinShaderDefine.UNITY_HARDWARE_TIER2.md) | UNITY\_HARDWARE\_TIER2 is set when compiling shaders for GraphicsTier.Tier2. |
| [UNITY\_HARDWARE\_TIER3](Rendering.BuiltinShaderDefine.UNITY_HARDWARE_TIER3.md) | UNITY\_HARDWARE\_TIER3 is set when compiling shaders for GraphicsTier.Tier3. |
| [UNITY\_COLORSPACE\_GAMMA](Rendering.BuiltinShaderDefine.UNITY_COLORSPACE_GAMMA.md) | UNITY\_COLORSPACE\_GAMMA is set when compiling shaders for Gamma Color Space. |
| [UNITY\_LIGHT\_PROBE\_PROXY\_VOLUME](Rendering.BuiltinShaderDefine.UNITY_LIGHT_PROBE_PROXY_VOLUME.md) | UNITY\_LIGHT\_PROBE\_PROXY\_VOLUME is set when Light Probe Proxy Volume feature is supported by the current graphics API and is enabled in the Graphics Tier settings. You can only set a Graphics Tier in the Built-in Render Pipeline. |
| [UNITY\_LIGHTMAP\_DLDR\_ENCODING](Rendering.BuiltinShaderDefine.UNITY_LIGHTMAP_DLDR_ENCODING.md) | UNITY\_LIGHTMAP\_DLDR\_ENCODING is set when lightmap textures are using double LDR encoding to store the values in the texture. |
| [UNITY\_LIGHTMAP\_RGBM\_ENCODING](Rendering.BuiltinShaderDefine.UNITY_LIGHTMAP_RGBM_ENCODING.md) | UNITY\_LIGHTMAP\_RGBM\_ENCODING is set when lightmap textures are using RGBM encoding to store the values in the texture. |
| [UNITY\_LIGHTMAP\_FULL\_HDR](Rendering.BuiltinShaderDefine.UNITY_LIGHTMAP_FULL_HDR.md) | UNITY\_LIGHTMAP\_FULL\_HDR is set when lightmap textures are not using any encoding to store the values in the texture. |
| [UNITY\_VIRTUAL\_TEXTURING](Rendering.BuiltinShaderDefine.UNITY_VIRTUAL_TEXTURING.md) | Is virtual texturing enabled and supported on this platform. |
| [UNITY\_PRETRANSFORM\_TO\_DISPLAY\_ORIENTATION](Rendering.BuiltinShaderDefine.UNITY_PRETRANSFORM_TO_DISPLAY_ORIENTATION.md) | Unity enables UNITY\_PRETRANSFORM\_TO\_DISPLAY\_ORIENTATION when Vulkan pre-transform is enabled and supported on the target build platform. |
| [UNITY\_ASTC\_NORMALMAP\_ENCODING](Rendering.BuiltinShaderDefine.UNITY_ASTC_NORMALMAP_ENCODING.md) | Unity enables UNITY\_ASTC\_NORMALMAP\_ENCODING when DXT5nm-style normal maps are used on Android, iOS or tvOS. |
| [SHADER\_API\_GLES30](Rendering.BuiltinShaderDefine.SHADER_API_GLES30.md) | SHADER\_API\_ES30 is set when the Graphics API is OpenGL ES 3 and the minimum supported OpenGL ES 3 version is OpenGL ES 3.0. |
| [SHADER\_API\_GLES31](Rendering.BuiltinShaderDefine.SHADER_API_GLES31.md) | SHADER\_API\_ES31 is set when the Graphics API is OpenGL ES 3 and the minimum supported OpenGL ES 3 version is OpenGL ES 3.1. |
| [SHADER\_API\_GLES32](Rendering.BuiltinShaderDefine.SHADER_API_GLES32.md) | SHADER\_API\_ES32 is set when the Graphics API is OpenGL ES 3 and the minimum supported OpenGL ES 3 version is OpenGL ES 3.2. |
| [UNITY\_UNIFIED\_SHADER\_PRECISION\_MODEL](Rendering.BuiltinShaderDefine.UNITY_UNIFIED_SHADER_PRECISION_MODEL.md) | Unity sets UNITY\_UNIFIED\_SHADER\_PRECISION\_MODEL if, in Player Settings, you set Shader Precision Model to Unified. |
| [UNITY\_PLATFORM\_SUPPORTS\_WAVE\_32](Rendering.BuiltinShaderDefine.UNITY_PLATFORM_SUPPORTS_WAVE_32.md) | Unity sets UNITY\_PLATFORM\_SUPPORTS\_WAVE\_32 when the target platform is known to support wave-level shader operations with a wave size of 32. |
| [UNITY\_PLATFORM\_SUPPORTS\_WAVE\_64](Rendering.BuiltinShaderDefine.UNITY_PLATFORM_SUPPORTS_WAVE_64.md) | Unity sets UNITY\_PLATFORM\_SUPPORTS\_WAVE\_64 when the target platform is known to support wave-level shader operations with a wave size of 64. |
| [UNITY\_NEEDS\_RENDERPASS\_FBFETCH\_FALLBACK](Rendering.BuiltinShaderDefine.UNITY_NEEDS_RENDERPASS_FBFETCH_FALLBACK.md) | UNITY\_NEEDS\_RENDERPASS\_FBFETCH\_FALLBACK is set when we need to generate a fallback for RenderPass due to the possibility of not having framebuffer fetch |
| [UNITY\_PLATFORM\_SUPPORTS\_DEPTH\_FETCH](Rendering.BuiltinShaderDefine.UNITY_PLATFORM_SUPPORTS_DEPTH_FETCH.md) | UNITY\_PLATFORM\_SUPPORTS\_DEPTH\_FETCH is set if RenderPass can use its depth attachment as input. |
