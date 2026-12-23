---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceBottleneckChangeHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceBottleneckChangeHandler.html"
source_sha256: 823f35591cb9c29974979664c8caa6bdd6e1458d724b7720b9da31e5d1843a83
---

# PerformanceBottleneckChangeHandler

## Declaration

```csharp
public delegate void PerformanceBottleneckChangeHandler(AdaptivePerformance.PerformanceBottleneckChangeEventArgs bottleneckEventArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bottleneckEventArgs | The [PerformanceBottleneckChangeEventArgs](AdaptivePerformance.PerformanceBottleneckChangeEventArgs.md) that describes the performance bottleneck state. |

### Description

You can subscribe to the bottleneck event delegate which sends the [PerformanceBottleneckChangeEventArgs](AdaptivePerformance.PerformanceBottleneckChangeEventArgs.md) when the bottleneck changes.
