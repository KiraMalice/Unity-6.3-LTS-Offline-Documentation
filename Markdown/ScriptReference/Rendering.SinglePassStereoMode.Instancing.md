---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SinglePassStereoMode.Instancing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SinglePassStereoMode.Instancing.html"
source_sha256: da373b3754e4a6f5145b6db9e16a5fe880b98bcc2427061031b3c9f647ad3624
---

# [SinglePassStereoMode](Rendering.SinglePassStereoMode.md).Instancing

## Declaration

```csharp

```

### Description

Render stereo using GPU instancing.

In instanced single-pass stereo rendering, the rendering pipeline traverses the scene graph only once and issues a single, instanced draw call for each render node, thus reducing the bandwidth required to render the scene. Scene culling and shadow map rendering is shared between both eyes. The main render target must be an array of render targets.  
  
 Special GPU hardware support is required for this mode to run. Depending on their graphics capabilities, certain GPUs can run this stereo rendering mode and others can run [SinglePassStereoMode.Multiview](Rendering.SinglePassStereoMode.Multiview.md). The two modes are otherwise very similar.
