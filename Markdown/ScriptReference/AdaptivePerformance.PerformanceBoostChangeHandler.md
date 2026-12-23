---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceBoostChangeHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceBoostChangeHandler.html"
source_sha256: 887c5b8ab677a557ab472bbdd378a99d8fb9fa9ae2f3ba53857efdc3ad9801ff
---

# PerformanceBoostChangeHandler

## Declaration

```csharp
public delegate void PerformanceBoostChangeHandler(AdaptivePerformance.PerformanceBoostChangeEventArgs boostEventArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boostEventArgs | The [PerformanceBoostChangeEventArgs](AdaptivePerformance.PerformanceBoostChangeEventArgs.md) that describes the boost event. |

### Description

You can subscribe to the boost event delegate which sends the [PerformanceBoostChangeEventArgs](AdaptivePerformance.PerformanceBoostChangeEventArgs.md) when a boost changes.
