---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SinglePassStereoMode.SideBySide.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SinglePassStereoMode.SideBySide.html"
source_sha256: 055a9944b97c1f1c1977365e1647a03d8ebe99046e51028483e99b107fd208cb
---

# [SinglePassStereoMode](Rendering.SinglePassStereoMode.md).SideBySide

## Declaration

```csharp

```

### Description

Render stereo to the left and right halves of a single, double-width render target.

In side-by-side single-pass stereo rendering, the rendering pipeline traverses the scene graph only once while issuing two draw calls for each render node. Each eye is rendered to one side of the render target. The main render target must be a twice as wide as a single-eye target. Scene culling and shadow map rendering is shared between both eyes. Side-by-side rendering is significantly faster than multi-pass rendering for VR, but is a little slower than instancing or multiview modes.
