---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-SurfaceShaderOptimize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-SurfaceShaderOptimize.html"
source_sha256: 93b8db5e44dd84043bc3d0dbaf03e9f971ec272f40ab4bbf0759d96139e16f02
---

# Optimize Surface Shaders

[Surface Shaders](SL-SurfaceShaders.md) are great for writing shaders that interact with lighting. However, their default options are tuned to cover a broad number of general cases. Tweak these for specific situations to make shaders run faster or at least be smaller:

- The `halfasview` for Specular shader types is even faster. The half-vector (halfway between lighting direction and view vector) is computed and normalized per vertex, and the [lighting function](SL-SurfaceShaderLighting.md) receives the half-vector as a parameter instead of the view vector.
- `noforwardadd` makes a shader fully support one-directional light in Forward rendering only. The rest of the lights can still have an effect as per-vertex lights or spherical harmonics. This is great to make your shader smaller and make sure it always renders in one pass, even with multiple lights present.
- `noambient` disables ambient lighting and spherical harmonics lights on a shader. This can make performance slightly faster.

## Additional resources

- [Optimize shader runtime performance](SL-ShaderPerformance.md)
