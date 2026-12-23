---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/runtime-performance-scaling-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/runtime-performance-scaling-introduction.html"
source_sha256: ff6c712b71cbafaa7572ae8f7486fd13d02b561a09f07cdfc76759171a0074ec
---

# Introduction to runtime performance scaling

Runtime performance scaling is the process of adjusting an application’s quality settings while it’s running. The goal is to maintain a stable frame rate and manage device resources like power and temperature by dynamically trading visual quality for performance.

## Systems for runtime performance scaling

In Unity, you can control quality settings at runtime with the following tools and APIs:

- [Dynamic Resolution](DynamicResolution-landing.md): Adjusts rendering resolution automatically to maintain a target frame rate in URP and HDRP.
- [QualitySettings](../ScriptReference/QualitySettings.md) API: Defines and changes between performance tiers with different settings for shadows, textures, and more.
- [Level of Detail (LOD)](LevelOfDetail.md): Modifies the complexity of rendered models by changing the LOD bias, using simpler or more detailed meshes based on performance needs.
- [Frame Timing Manager](frame-timing-manager.md): Provides low-level CPU and GPU timing data, enabling scripts to detect performance bottlenecks and respond as needed.

You can also use the [Adaptive Performance](adaptive-performance/adaptive-performance.md) system, which monitors device performance and automatically manages these foundational features and APIs to meet your performance targets. This system is especially useful on mobile devices, where hardware constraints can change rapidly.

## Additional resources

- [Memory in Unity](performance-memory.md)
- [Unity Profiler](Profiler.md)
- [Profiling tools](performance-profiling-tools.md)
- [Graphics performance and profiling](graphics-performance-profiling.md)
