---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/lighting-birp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/lighting-birp.html"
source_sha256: a1e09378f8d6067058599700aa031cd0e1bff7d9d90433963918134963f9d7e8
---

# Lighting in the Built-In Render Pipeline

Resources and approaches for lighting in the Built-In Render Pipeline.

| **Page** | **Description** |
| --- | --- |
| [Per-pixel and per-vertex lights in the Built-In Render Pipeline](PerPixelLights-BuiltIn.md) | Learn about how Unity categorizes Light components so they light objects per-pixel or per-vertex. |
| [Emit light from a GameObject](lighting-emissive-materials.md) | Make a material emissive so that it emits light across its surface area. |
| [Create cookies](creating-cookies-built-in-render-pipeline.md) | Create a cookie by creating a grayscale texture, importing the texture into Unity, then converting the brightness of the texture to alpha. |
| [Customize how shaders contribute lightmap data](MetaPass.md) | Make shaders compatible with lightmap textures. |
| [Shadows in the Built-In Render Pipeline](shadows-in-birp.md) | Set the resolution of the shadow map a Light component generates. |
| [Configure a GameObject to sample more Light Probes](LightProbeProxyVolume-landing.md) | To make lighting more realistic, use Light Probe Proxy Volumes to configure a GameObject to sample multiple Light Probes. |
| [Blend Reflection Probes](blend-reflection-probes-birp.md) | Enable Unity gradually fading between the cubemap textures from different Reflection Probes, as a reflective GameObject passes between them. |
| [Optimize lighting](lighting-optimize-builtin.md) | Avoid Unity using multiple render passes to render GameObjects, or doing too much work to render lighting. |
| [Troubleshooting emissive materials not rendering](ts-emissive-mats-not-rendering.md) | Fix issues causing emissive materials to not render as brightly as intended. |
| [Light component Inspector window reference](class-Light.md) | Explore the properties and settings in the Light component Inspector window to customize settings specific to the Built-In Render Pipeline. |
