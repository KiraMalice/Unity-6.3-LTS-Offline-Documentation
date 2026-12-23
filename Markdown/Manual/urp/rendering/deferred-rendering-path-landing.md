---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/rendering/deferred-rendering-path-landing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/rendering/deferred-rendering-path-landing.html"
source_sha256: 81a8696920a11ae468b70abf4b9a70931f5a77b87d35d94e77d60b5e28bfe23f
---

# Deferred and Deferred+ rendering paths in URP

![Scene rendered with the Deferred Rendering Path](../../../../uploads/urp/rendering-deferred/deferred-intro-image.png)


Scene rendered with the Deferred Rendering Path

Resources for using the Deferred and Deferred+ rendering paths. The Deferred rendering path has no limit on the number of lights that can affect an opaque GameObject, however the Deferred+ rendering path uses [Forward+](forward-rendering-paths.md) instead of Forward for the transparent pass and for the forward only opaque pass, and has the same light limit as Forward+.

| **Page** | **Description** |
| --- | --- |
| [Render passes in the Deferred and Deferred+ rendering path](render-passes-deferred.md) | Learn about the sequence of render pass events in the Deferred rendering path. |
| [G-buffer layout in the Deferred and Deferred+ rendering path](g-buffer-layout.md) | Understand how Unity stores material attributes in the geometry buffer (G-buffer) in the Deferred rendering path. |
| [Enable accurate G-buffer normals in the Deferred and Deferred+ rendering path in URP](accurate-g-buffer-normals.md) | Configure how Unity encodes normals when it stores them in the G-buffer. |
| [Blend terrain accurately in the Deferred and Deferred+ rendering paths](deferred-rendering-path-introduction.md) | Learn about how the Deferred rendering path works, and its limitations. |
| [Make a shader compatible with the Deferred or Deferred+ rendering paths in URP](make-shader-compatible-with-deferred.md) | Use the `LightMode` tag in a shader to make the shader compatible with the Deferred rendering path. |
