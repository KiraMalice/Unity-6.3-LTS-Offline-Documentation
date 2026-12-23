---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/shader-normal-family-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/shader-normal-family-reference.html"
source_sha256: 536f25221ba1c2fff9a5e23eb62664bec8b7fe851f1ba75a16842d98e03b933f
---

# Normal Shader Family reference

**Note.** Unity 5 introduced the [Standard Shader](shader-StandardShader.md) which replaces these shaders.

The information in this section is a reference for the basic legacy shaders in Unity.

| **Topic** | **Description** |
| --- | --- |
| **[Normal Shader Family overview](shader-NormalFamily.md)** | Reference for the basic legacy shaders in Unity suitable for most opaque objects. |
| **[Vertex-Lit](shader-NormalVertexLit.md)** | Reference for the legacy Vertex-Lit shader, which calculates lighting per-vertex. |
| **[Diffuse](shader-NormalDiffuse.md)** | Reference for the legacy Diffuse shader, which provides basic matte lighting. |
| **[Specular](shader-NormalSpecular.md)** | Reference for the legacy Specular shader, which adds a specular highlight based on the alpha channel. |
| **[Bumped Diffuse](shader-NormalBumpedDiffuse.md)** | Reference for the legacy Bumped Diffuse shader, which adds surface detail using a normal map. |
| **[Bumped Specular](shader-NormalBumpedSpecular.md)** | Reference for the legacy Bumped Specular shader, which combines a normal map with a specular highlight. |
| **[Parallax Diffuse](shader-NormalParallaxDiffuse.md)** | Reference for the legacy Parallax Diffuse shader, which adds depth to the surface using a parallax map. |
| **[Parallax Bumped Specular](shader-NormalParallaxSpecular.md)** | Reference for the legacy Parallax Bumped Specular shader, which combines a parallax map with a specular highlight. |
| **[Decal](shader-NormalDecal.md)** | Reference for the legacy Decal shader, which adds a second texture with an alpha channel for additional details. |
| **[Diffuse Detail](shader-NormalDiffuseDetail.md)** | Reference for the legacy Diffuse Detail shader, which blends a second detail texture that appears as the camera gets closer. |

## Additional resources

- [Standard Shader in the Built-In Render Pipeline](shader-StandardShader-landing.md)
- [Prebuilt shaders in the Built-In Render Pipeline](shader-built-in-birp.md)
