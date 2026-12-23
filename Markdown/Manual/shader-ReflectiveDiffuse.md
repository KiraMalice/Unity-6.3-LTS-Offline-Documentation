---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/shader-ReflectiveDiffuse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/shader-ReflectiveDiffuse.html"
source_sha256: 55215a51ebad4b5b4f835a96ee069ddacd26f91b0cf7838859827c921876bfe5
---

# Reflective Diffuse

**Note.** Unity 5 introduced the [Standard Shader](shader-StandardShader.md) which replaces this shader.

## Reflective Properties

**Note.** Unity 5 introduced the [Standard Shader](shader-StandardShader.md) which replaces this shader.

This shader will simulate reflective surfaces such as cars, metal objects etc. It requires an environment Cubemap which will define what exactly is reflected. The main texture’s alpha channel defines the strength of reflection on the object’s surface. Any scene lights will add illumination on top of what is reflected.

## Diffuse Properties

Diffuse computes a simple (Lambertian) lighting model. The lighting on the surface decreases as the angle between it and the light decreases. The lighting depends only on this angle, and does not change as the camera moves or rotates around.

## Performance

Generally, this shader is cheap to render. For more details, please view the [Shader Peformance page](shader-Performance.md).

ReflectiveDiffuse
