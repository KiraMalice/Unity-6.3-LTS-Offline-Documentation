---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/metal-requirements-and-compatibility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/metal-requirements-and-compatibility.html"
source_sha256: 613beab9a34ba6dcb307a8ab9662fee2b828c8beee1a7f3a7b923916db6f61f0
---

# Metal requirements and compatibility

This page lists the requirements for using Metal as well as the features that Metal is compatible with.

## Platform compatibility

Unity supports Metal for the Unity Player on iOS, tvOS, and macOS. Unity also supports Metal for the Unity Editor on macOS.

## Hardware compatibility

Unity supports Metal for all Apple devices that Unity supports.

## Render pipeline compatibility

| **Feature** | **Built-in Render Pipeline** | **Universal Render Pipeline (URP)** | **High Definition Render Pipeline (HDRP)** | **Custom Scriptable Render Pipeline (SRP)** |
| --- | --- | --- | --- | --- |
| **Metal** | Yes | Yes | Yes (macOS only) | Yes |

## Shader compatibility

- Metal supports shaders that have a minimum [shader compilation target](SL-ShaderCompileTargets.md) of 3.5.
- Metal doesn’t support geometry shaders.

## Additional resources

- [Use 16-bit precision in shaders](SL-Use16BitPrecisionInShaders.md)
- [Writing shaders for different graphics APIs](SL-PlatformDifferences.md)
