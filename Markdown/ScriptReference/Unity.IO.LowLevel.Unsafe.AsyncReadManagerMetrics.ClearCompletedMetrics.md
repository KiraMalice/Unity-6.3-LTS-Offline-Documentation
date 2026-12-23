---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.ClearCompletedMetrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.ClearCompletedMetrics.html"
source_sha256: 212b3a4afadbf91bdcfeca9d8b66d5d0f19869954d419b3388f6b4baf79c0f74
---

# [AsyncReadManagerMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.md).ClearCompletedMetrics

## Declaration

```csharp
public static void ClearCompletedMetrics();
```

### Description

Clears the metrics for all completed requests, including failed and canceled requests.

You can also clear metrics data when you call [GetMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetMetrics.md) or [GetCurrentSummaryMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.GetCurrentSummaryMetrics.md) by passing in the appropriate AsyncReadManager.Flags.
Consider how and when you clear metrics data. You want to avoid collecting duplicate metrics records, but you also want to avoid deleting data you haven’t accessed yet.
Avoid calling this function from more than one place in your application. For example, if you had two classes attempting to measure these metrics independently, clearing the data in one class would interfere with the other since all the metrics for completed read requests are removed.
