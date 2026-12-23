---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/dots-instancing-shaders-support.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/dots-instancing-shaders-support.html"
source_sha256: 5406fd184da900b64ecd9104c1af0d9f627c34ca4c9013ca2a8395f414152fb5
---

# Support DOTS Instancing in a a custom shader in URP

To support DOTS Instancing, a shader needs to do the following:

- Use shader model 4.5 or newer. Specify `#pragma target 4.5` or higher.
- Support the `DOTS_INSTANCING_ON` keyword. Declare this with `#pragma multi_compile _ DOTS_INSTANCING_ON`.
- Declare at least one block of DOTS Instanced properties each of which has least one property. For more information, see [Declaring DOTS Instanced properties](dots-instancing-shaders-unity-dots-instanced-prop.md).

**Note**: Shader Graphs and shaders that Unity provides in URP and HDRP support DOTS Instancing.
