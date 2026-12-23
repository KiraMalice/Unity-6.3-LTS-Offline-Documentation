---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/shader-SelfIllumDiffuse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/shader-SelfIllumDiffuse.html"
source_sha256: 1ef150140294ab513706f675d5ba2a27be598a1658e6385fd7d58593b63e798c
---

# Self-Illuminated Diffuse

**Note.** Unity 5 introduced the [Standard Shader](shader-StandardShader.md) which replaces this shader.

![Self-Illuminated Diffuse shader.](../../uploads/Shaders/Shader-IllumDiffuse.jpg)


Self-Illuminated Diffuse shader.

## Self-Illuminated Properties

**Note.** Unity 5 introduced the [Standard Shader](shader-StandardShader.md) which replaces this shader.

This shader allows you to define bright and dark parts of the object. The alpha channel of a secondary texture will define areas of the object that “emit” light by themselves, even when no light is shining on it. In the alpha channel, black is zero light, and white is full light emitted by the object. Any scene lights will add illumination on top of the shader’s illumination. So even if your object does not emit any light by itself, it will still be lit by lights in your scene.

## Diffuse Properties

Diffuse computes a simple (Lambertian) lighting model. The lighting on the surface decreases as the angle between it and the light decreases. The lighting depends only on this angle, and does not change as the camera moves or rotates around.

## Performance

Generally, this shader is cheap to render. For more details, please view the [Shader Peformance page](shader-Performance.md).

SelfIllumDiffuse
