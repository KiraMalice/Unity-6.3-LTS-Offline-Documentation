---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-BuiltinIncludes-Lighting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-BuiltinIncludes-Lighting.html"
source_sha256: 63f9066db57960f534a5c067c1eb1e2fe033af9f2a800728f3e503ed08f735a4
---

# Lighting variables in the Built-In Render Pipeline reference

Find the built-in shader variables that control lighting in the Built-In Render Pipeline.

Light parameters are passed to shaders in different ways depending on which [Rendering Path](RenderingPaths.md) is used,
and which LightMode [Pass Tag](SL-PassTags.md) is used in the shader.

[Forward rendering](RenderTech-ForwardRendering.md) (`ForwardBase` and `ForwardAdd` pass types):

| **Name** | **Type** | **Value** |
| --- | --- | --- |
| \_LightColor0 *(declared in UnityLightingCommon.cginc)* | fixed4 | Light color. |
| \_WorldSpaceLightPos0 | float4 | Directional lights: (world space direction, 0). Other lights: (world space position, 1). |
| unity\_WorldToLight *(declared in AutoLight.cginc)* | float4x4 | World-to-light matrix. Used to sample cookie & attenuation textures. |
| unity\_4LightPosX0, unity\_4LightPosY0, unity\_4LightPosZ0 | float4 | *(ForwardBase pass only)* world space positions of first four non-important point lights. |
| unity\_4LightAtten0 | float4 | *(ForwardBase pass only)* attenuation factors of first four non-important point lights. |
| unity\_LightColor | half4[4] | *(ForwardBase pass only)* colors of the first four non-important point lights. |
| unity\_WorldToShadow | float4x4[4] | World-to-shadow matrices. One matrix for Spot Lights, up to four for directional light cascades. |

Deferred shading, used in the lighting pass shader (all declared in UnityDeferredLibrary.cginc):

| **Name** | **Type** | **Value** |
| --- | --- | --- |
| \_LightColor | float4 | Light color. |
| unity\_WorldToLight | float4x4 | World-to-light matrix. Used to sample cookie & attenuation textures. |
| unity\_WorldToShadow | float4x4[4] | World-to-shadow matrices. One matrix for Spot Lights, up to four for directional light cascades. |

Spherical harmonics coefficients (used by ambient and light probes) are set up for `ForwardBase` and `Deferred`
pass types. They contain 3rd order SH to be evaluated by world space normal (see `ShadeSH9` from [UnityCG.cginc](SL-BuiltinIncludes.md)).
The variables are all half4 type, `unity_SHAr` and similar names.

[Vertex-lit rendering](RenderTech-VertexLit.md) (`Vertex` pass type):

Up to 8 lights are set up for a `Vertex` pass type; always sorted starting from the brightest one. So if you want
to render objects affected by two lights at once, you can just take first two entries in the arrays. If there are fewer than eight
lights affecting the object, the rest will have their color set to black.

| **Name** | **Type** | **Value** |
| --- | --- | --- |
| unity\_LightColor | half4[8] | Light colors. |
| unity\_LightPosition | float4[8] | View-space light positions. (-direction,0) for directional lights; (position,1) for Point or Spot Lights. |
| unity\_LightAtten | half4[8] | Light attenuation factors. *x* is cos(spotAngle/2) or –1 for non-Spot Lights; *y* is 1/cos(spotAngle/4) or 1 for non-Spot Lights; *z* is quadratic attenuation; *w* is squared light range. |
| unity\_SpotDirection | float4[8] | View-space Spot Lights positions; (0,0,1,0) for non-Spot Lights. |

## Additional resources

- [ShaderLab pass tags in the Built-In Render Pipeline reference](SL-BuiltinIncludes-PassTags.md)
- [Pass tags in ShaderLab reference](SL-PassTags.md)
- [Introduction to rendering paths in the Built-In Render Pipeline](RenderingPaths.md)
