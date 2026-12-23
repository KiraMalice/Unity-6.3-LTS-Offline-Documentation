---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SinglePassStereoMode.Multiview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SinglePassStereoMode.Multiview.html"
source_sha256: ba3e8428e2962084adc4c88ad88948d3f03506334c7d49a45f000d8c6f50fdb1
---

# [SinglePassStereoMode](Rendering.SinglePassStereoMode.md).Multiview

## Declaration

```csharp

```

### Description

Render stereo using OpenGL multiview.

In multiview single-pass stereo rendering, the rendering pipeline traverses the scene graph only once and issues a single, instanced draw call for each render node, thus reducing the bandwidth required to render the scene. Scene culling and shadow map rendering is shared between both eyes. The main render target must be an array of render targets.  
  
 Special GPU hardware support is required for this mode to run. Depending on their graphics capabilities, certain GPUs can run this stereo rendering mode and others can run [SinglePassStereoMode.Instancing](Rendering.SinglePassStereoMode.Instancing.md). The two modes are otherwise very similar.
