---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics.AverageThroughputMBPerSecond.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics.AverageThroughputMBPerSecond.html"
source_sha256: 181ea0ce08eb71aea75b7bf3ac901e276bdbdd0628e6554b902fdbfb8cc09646
---

# [AsyncReadManagerSummaryMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics.md).AverageThroughputMBPerSecond

## Declaration

```csharp
public float AverageThroughputMBPerSecond;
```

### Description

The mean rate of request throughput, in Mbps, for read request metrics included in the summary calculation.

This is similar to [bandwidth](Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics-bandwidth.md), but takes into account the waiting time as well as reading time.
