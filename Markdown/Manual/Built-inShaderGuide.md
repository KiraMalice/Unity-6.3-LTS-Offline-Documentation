---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/Built-inShaderGuide.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/Built-inShaderGuide.html"
source_sha256: caca09a5d29f119414bbeb6bb9844f22bc0c52a4b8399acd06ed55e82e6f7bb4
---

# Legacy prebuilt shaders

Prior to the introduction of the [Physically Based Standard Shader](shader-StandardShader.md), Unity was supplied with more than eighty built-in shaders which each served different purposes. These shaders are still included and available for use in Unity for backwards compatibility but we recommend you use the Standard Shader wherever possible for new projects.

This section begins by explaining how to use the legacy built-in shaders to maximum effect. The remainder of the section details all the available shaders, grouped into related “families”.

| **Topic** | **Description** |
| --- | --- |
| **[Usage and Performance of Built-in Shaders](shader-Performance.md)** | Learn how Materials, rendering paths, and vertex- versus pixel-lit models affect legacy shader performance. |
| **[Normal Shader Family reference](shader-normal-family-reference.md)** | Reference for legacy opaque Normal-family shaders. |
| **[Transparent Shader Family](shader-transparent-reference.md)** | Reference for legacy shaders that blend full or partial transparency from the base texture alpha. |
| **[Transparent Cutout Shader Family](shader-transparent-cutout-reference.md)** | Reference for legacy cutout shaders with hard opaque and transparent regions. |
| **[Self-Illuminated Shader Family](shader-self-illuminated-reference.md)** | Reference for legacy shaders that self-illuminate from texture without requiring scene lights. |
| **[Reflective Shader Family](shader-reflective-family-reference.md)** | Reference for legacy shaders that reflect an assigned cubemap with per-texel reflectivity. |

## Additional resources

- [Prebuilt shaders in URP](urp/shaders-in-universalrp.md)
- [Standard Shader in the Built-In Render Pipeline](shader-StandardShader-landing.md)
