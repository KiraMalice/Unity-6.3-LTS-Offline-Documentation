---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceLevelChangeHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceLevelChangeHandler.html"
source_sha256: 6fc46d22d4abcd62ab1ee150564092e190c86f3df7dcfd60b30c4500cb927389
---

# PerformanceLevelChangeHandler

## Declaration

```csharp
public delegate void PerformanceLevelChangeHandler(AdaptivePerformance.PerformanceLevelChangeEventArgs levelChangeEventArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| levelChangeEventArgs | The performance level change event is sent to the delegate via the level change event argument. |

### Description

You can subscribe to the performance level event delegate which sends the [PerformanceLevelChangeEventArgs](AdaptivePerformance.PerformanceLevelChangeEventArgs.md) when the performance level changes.
