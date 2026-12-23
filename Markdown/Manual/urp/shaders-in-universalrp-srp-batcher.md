---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/shaders-in-universalrp-srp-batcher.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/shaders-in-universalrp-srp-batcher.html"
source_sha256: 40a76106f62a3562380544b8a7314374907be1ce394f01fcc1960624317747ae
---

# Make a URP shader compatible with the SRP Batcher

To ensure that a Shader is SRP Batcher compatible:

- Declare all Material properties in a single CBUFFER called `UnityPerMaterial`.
- Declare all built-in engine properties, such as `unity_ObjectToWorld` or `unity_WorldTransformParams`, in a single CBUFFER called `UnityPerDraw`.

For more information on the SRP Batcher, refer to the documentation on the [Scriptable Render Pipeline (SRP) Batcher](https://docs.unity3d.com/Manual/SRPBatcher.html).
