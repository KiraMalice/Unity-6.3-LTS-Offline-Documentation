---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/metal-optimize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/metal-optimize.html"
source_sha256: a1fae63e890591502e5a597e8864d0d7a6e9222cce423f531115f25c8745186e
---

# Optimize Metal graphics

Metal supports multiple optimizations that you can use to increase the performance of your application.

## Use memoryless render targets

Metal supports memoryless render targets which enables you to render to a [RenderTexture](../ScriptReference/RenderTexture.md) without backing it up in system memory. Unity only stores the contents temporarily in the on-tile memory during rendering.

Metal supports memoryless render targets on mobile devices from iOS 10.0, tvOS 10.0, visionOS 1.0, and on desktop devices (including Apple silicon) from macOS 11.

## Additional resources

- [RenderTexture.memorylessMode](../ScriptReference/RenderTexture-memorylessMode.md)
