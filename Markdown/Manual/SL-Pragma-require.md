---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-Pragma-require.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-Pragma-require.html"
source_sha256: 050c5c0a8164517bd3a9cc4daef5f79af1014525db364d037e0b9c8c46c8c245
---

# HLSL pragma require command reference

Here are all the valid values for the `#pragma require` directive.

| **Value** | **Description** |
| --- | --- |
| `2darray` | 2D texture arrays are a supported data type. |
| `barycentrics` | The `SV_Barycentrics` input semantic and the `GetAttributeAtVertex` method are supported. |
| `compute` | Compute shaders, structured buffers, and atomic operations are supported. |
| `cubearray` | Cubemap arrays are a supported data type. |
| `derivatives` | Pixel shader derivative instructions (ddx/ddy) are supported. |
| `fragcoord` | Pixel location (XY on screen, ZW depth in clip space) input in pixel shader is supported. |
| `framebufferfetch` or `fbfetch` | The ability to get the current framebuffer from GPU memory is supported. This process is sometimes called framebuffer fetch. For more information, refer to [Writing shaders for different graphics APIs](SL-PlatformDifferences.md). |
| `geometry` | Geometry shader stages are supported. |
| `inlineraytracing` | Inline ray tracing is supported, so you can generate ray queries in the rasterization and compute stages of a shader. Refer to [SystemInfo.supportsInlineRayTracing](../ScriptReference/SystemInfo-supportsInlineRayTracing.md) for more information. |
| `instancing` | SV\_InstanceID input system value is supported. |
| `int64` | 64-bit integer operations are supported. |
| `int64bufferatomics` | Thread-safe 64-bit integer operations in buffers are supported. |
| `int64groupsharedatomics` | Thread-safe 64-bit integer operations in `groupshared` variables are supported. |
| `integers` | Integers are a supported data type, including bit/shift operations.  **Note:** Internally, this also automatically adds `interpolators15` to the list of requirements. |
| `interpolators10` | At least 10 vertex-to-fragment interpolators (“varyings”) are available. |
| `interpolators15` | At least 15 vertex-to-fragment interpolators (“varyings”) are available.  **Note:** Internally, this also automatically adds `integers` to the list of requirements. |
| `interpolators32` | At least 32 vertex-to-fragment interpolators (“varyings”) are available. |
| `mrt4` | At least 4 render targets are supported. |
| `mrt8` | At least 8 render targets are supported. |
| `msaatex` | The ability to access multi-sampled textures (Texture2DMS in HLSL) is supported. |
| `native16bit` | Native 16-bit types are supported for arithmetic operations and storage buffers, without conversion to 32-bit types. For more information, refer to [Use 16-bit precision in shaders](SL-Use16BitPrecisionInShaders.md). |
| `quadshuffle` | Operations that let a thread read a value from other threads in its quad are supported. |
| `randomwrite` or `uav` | “Random write” (UAV) textures are supported. |
| `samplelod` | Explicit texture LOD sampling (tex2Dlod / SampleLevel) is supported. |
| `setrtarrayindexfromanyshader` | Setting the render target array index from any shader stage (not just the geometry shader stage) is supported. |
| `sparsetex` | Sparse textures with residency info (“Tier2” support in DirectX terms; `CheckAccessFullyMapped` HLSL function). |
| `tesshw` | Hardware tessellation is supported, but not necessarily tessellation (hull/domain) shader stages. For example, Metal supports tessellation, but not hull or domain stages. |
| `tessellation` | Tessellation (hull/domain) shader stages are supported. |
| `wavebasic` | Basic wave operations are supported. For more information about wave operations, refer to the [Shader Model 6 documentation](https://learn.microsoft.com/en-us/windows/win32/direct3dhlsl/shader-model-6-0) on the Microsoft website. |
| `waveballot` | Operations that check which threads in a wave meet a condition are supported. |
| `wavemath` | Operations that perform arithmetic across the threads in a wave are supported. |
| `wavemultiprefix` | Shader Model 6.5 operations that find matching threads and calculate running totals are supported. |
| `waveshuffle` | Operations that let one thread read a value from another thread are supported. |
| `wavevote` | Operations that check a condition across all the threads in a wave are supported. |
