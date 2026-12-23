---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/shader-NormalDiffuse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/shader-NormalDiffuse.html"
source_sha256: e59ba99e2a80ff68a609fcbfd67c0ac9f4c5a89a6f9ae2b55ef5ebbd3a188a48
---

# Diffuse

**Note.** Unity 5 introduced the [Standard Shader](shader-StandardShader.md) which replaces this shader.

![Normal Diffuse shader.](../../uploads/Shaders/Shader-NormalDiffuse.jpg)


Normal Diffuse shader.

## Diffuse Properties

Diffuse computes a simple (Lambertian) lighting model. The lighting on the surface decreases as the angle between it and the light decreases. The lighting depends only on this angle, and does not change as the camera moves or rotates around.

## Performance

Generally, this shader is cheap to render. For more details, please view the [Shader Peformance page](shader-Performance.md).

NormalDiffuse
