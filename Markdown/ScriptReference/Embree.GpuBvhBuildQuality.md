---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Embree.GpuBvhBuildQuality.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Embree.GpuBvhBuildQuality.html"
source_sha256: b0b9ea80115e4afb9e8fbfd402e6fd10e78d0b9ef733cc4bbde774d603bb0cce
---

# GpuBvhBuildQuality

enumeration

## Declaration

```csharp

```

### Description

BVH build quality.

The quality levels represent a trade-off between acceleration structure build performance and ray tracing performance. The slower the acceleration structure build speed, the higher the runtime ray tracing performance is.

### Properties

| Property | Description |
| --- | --- |
| [Low](Embree.GpuBvhBuildQuality.Low.md) | Faster build time, slower ray tracing performance. Can be beneficial for dynamic scenes. |
| [Medium](Embree.GpuBvhBuildQuality.Medium.md) | This level balances the build time and ray tracing performance. |
| [High](Embree.GpuBvhBuildQuality.High.md) | Highest possible ray tracing performance, slowest build time. This quality level uses spatial splits when enabled. |
