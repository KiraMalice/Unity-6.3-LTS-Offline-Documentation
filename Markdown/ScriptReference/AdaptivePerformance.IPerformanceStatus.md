---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IPerformanceStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IPerformanceStatus.html"
source_sha256: bba6c584aed2e53f3e8e32b88f7f329c615c02348129eb02e9b95e689e9fb67d
---

# IPerformanceStatus

interface in
UnityEngine.AdaptivePerformance

## Declaration

```csharp

```

### Description

You can use the performance status interface to obtain performance metrics, frame timing, and subscribe to bottleneck and performance event changes.

### Properties

| Property | Description |
| --- | --- |
| [FrameTiming](AdaptivePerformance.IPerformanceStatus.FrameTiming.md) | Allows you to query the latest frame timing measurements. |
| [PerformanceMetrics](AdaptivePerformance.IPerformanceStatus.PerformanceMetrics.md) | Allows you to query the latest performance metrics. |
| [PerformanceMode](AdaptivePerformance.IPerformanceStatus.PerformanceMode.md) | Allows you to query the latest performance mode. |

### Events

| Event | Description |
| --- | --- |
| [PerformanceBoostChangeEvent](AdaptivePerformance.IPerformanceStatus.PerformanceBoostChangeEvent.md) | Subscribe to events and get updates when the the current CPU or GPU is boosted. |
| [PerformanceBottleneckChangeEvent](AdaptivePerformance.IPerformanceStatus.PerformanceBottleneckChangeEvent.md) | Subscribe to performance events and get updates when the bottleneck changes. |
| [PerformanceLevelChangeEvent](AdaptivePerformance.IPerformanceStatus.PerformanceLevelChangeEvent.md) | Subscribe to events and get updates when the the current CPU or GPU level changes. |
