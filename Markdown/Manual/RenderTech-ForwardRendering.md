---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/RenderTech-ForwardRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/RenderTech-ForwardRendering.html"
source_sha256: fb7ff3249927ec9913854cc02338d966a9fc103dd98d25f153f21fc27c817280
---

# Forward rendering path in the Built-In Render Pipeline

The Forward rendering path renders each GameObject in one or more render passes, depending on the lights that affect the object.

Lights themselves are also treated differently by the Forward rendering path, depending on their settings and intensity. For more information, refer to [Per-pixel and per-vertex lights](PerPixelLights-BuiltIn.md).

## Render passes

For each GameObject, Unity first renders the Base Pass, which renders the following:

- One per-pixel light that affects the GameObject.
- All the per-vertex and spherical harmonics (SH) lights that affect the GameObject.
- Lightmap data for the GameObject
- Ambient lighting
- Emissive lighting
- Shadows from directional lights

**Note:** Lightmapped objects don’t receive lighting from SH lights.

Unity then renders one Additional Pass for each per-pixel light that affects the GameObject. Unity doesn’t render shadows for these lights.

## Additional resources

- [Introduction to rendering paths](rendering-paths-introduction.md)
- [Per-pixel and per-vertex lights](PerPixelLights-BuiltIn.md)
