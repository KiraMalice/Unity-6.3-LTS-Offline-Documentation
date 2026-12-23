---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/svt-streaming-virtual-texturing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/svt-streaming-virtual-texturing.html"
source_sha256: e30d085cea9ec62876edb7288a75c38e9a88226634aae53fb493fa858fa7e7b4
---

# Streaming Virtual Texturing

This feature is experimental and not ready for production use. The feature and documentation might be changed or removed in the future.

Streaming Virtual Texturing (SVT) is a feature that reduces GPU memory usage and texture loading times when you have many high resolution textures in your Scene. It splits textures into tiles, and progressively uploads these tiles to GPU memory when they are needed.

SVT lets you set a fixed memory cost. For full texture quality, the required GPU cache size depends mostly on the frame resolution, and not the number or resolution of textures in the Scene. The more high resolution textures you have in your Scene, the more GPU memory you can save with SVT.

The workflow requires no additional import time, no additional build step, and no additional streaming files. You work with regular Unity Textures in the Unity Editor.

| **Topic** | **Description** |
| --- | --- |
| **[Streaming Virtual Texturing requirements and compatibility](svt-requirements-compatibility.md)** | System requirements and render pipeline compatibility for Streaming Virtual Texturing. |
| **[How Streaming Virtual Texturing works](svt-how-it-works.md)** | Understand how the system divides textures into tiles and streams them into GPU memory. |
| **[Enabling Streaming Virtual Texturing in your project](svt-enable-in-project.md)** | Enable Virtual Texturing in the Player Settings to begin using the feature. |
| **[Using Streaming Virtual Texturing in Shader Graph](svt-use-in-shader-graph.md)** | Stream textures in custom shaders using the Virtual Texture Property and Sample Virtual Texture node. |
| **[Cache Management for Virtual Texturing](svt-cache-management.md)** | Configure CPU and GPU cache sizes to manage memory usage and prevent cache thrashing. |
| **[Marking textures as “Virtual Texturing Only”](svt-marking-textures.md)** | Optimize memory and loading times by marking textures exclusively for Virtual Texturing. |
| **[Virtual Texturing error material](svt-error-material.md)** | Diagnose validation errors that cause materials to render with a purple and blue checkerboard pattern. |
| **[Virtual Texturing Profiler module](profiler-virtual-texturing-module.md)** | Analyze virtual texturing performance and memory usage using the Profiler window. |

## Additional resources

- [Loading textures asynchronously](LoadingTextureandMeshData-introduction.md)
- [Textures reference](textures-reference.md)
