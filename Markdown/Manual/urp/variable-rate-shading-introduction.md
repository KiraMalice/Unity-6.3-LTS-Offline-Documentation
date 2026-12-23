---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/variable-rate-shading-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/variable-rate-shading-introduction.html"
source_sha256: 8523b39698dfa5ede54b4af53987ebaa423a1881cec1c63cb6fa9a515f682a2f
---

# Introduction to variable rate shading

Complex graphics rendering that requires shader calculations for every pixel can create significant GPU performance bottlenecks. Variable rate shading (VRS) is an optimization technique that allows you to vary the rate of pixel shader execution across the screen. On supported GPUs, pixels are grouped into logical tiles where every pixel in a tile uses the same rendering quality. This technique reduces GPU overhead while maintaining image quality where required.

You can use VRS to reduce the shading rate in screen areas where lower visual quality is less noticeable. For example, you can do the following:

- Reduce the shading rate of screen areas occluded by transparent UI elements.
- Use motion vectors to reduce the shading rate in areas affected by motion blur, where visual quality is already reduced by the blur effect.

## Supported platforms

Variable rate shading requires specific GPU hardware and graphics API support. It is supported on the following platforms:

- Windows: DirectX 12 (DX12) API with VRS-capable GPU
- Android: Vulkan API with fragment shading rate support
- Consoles: PlayStation®5, Xbox Series X|S

## Additional resources

- [Optimize Renderer Features with Variable Rate Shading in Unity 6.1](https://discussions.unity.com/t/optimize-renderer-features-with-variable-rate-shading-in-unity-6-1/1605893) (Unity Discussions)
- [Shading rate demo project](https://github.com/Unity-Technologies/shading-rate-demo)
- [Implement variable rate shading](variable-rate-shading-implementation.md)
