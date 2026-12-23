---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/adaptive-performance/performance-metrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/adaptive-performance/performance-metrics.html"
source_sha256: 478126dff083792a03b16076e913a164d80d7b210a3cb3e96df43739d053f8c4
---

# Collect performance metrics

Access and monitor real-time performance metrics to understand device behavior and application bottlenecks.

Adaptive Performance tracks several performance metrics and updates them every frame. To access these metrics, use the [`IPerformanceStatus`](../../ScriptReference/AdaptivePerformance.IPerformanceStatus.md) interface.

| **Topic** | **Description** |
| --- | --- |
| [**Adaptive Performance Profiler integration**](profiler-integration.md) | Visualize Adaptive Performance metrics in the Unity Profiler. |
| [**Track timing and thermal data**](track-timing-thermal-data.md) | Retrieve real-time device information using the Adaptive Performance API, including frame timing, performance bottlenecks, CPU core configuration, and thermal warnings. |
| [**Scalers**](scalers.md) | Control specific quality settings at runtime using scalers. These components enable Adaptive Performance to automatically make adjustments based on the device’s current performance. |

## Additional resources

- [Apply performance optimizations](performance-optimization-strategies.md)
- [Scripting with Adaptive Performance](scripting-api.md)
- [Check for feature support](check-feature-support.md)
