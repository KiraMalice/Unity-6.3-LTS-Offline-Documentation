---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.TimeInQueueMicroseconds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.TimeInQueueMicroseconds.html"
source_sha256: 1a484769ba36bb8f4e1dc6f8aa962c319e5b6ffe51e770e4914d3bebea390a7e
---

# [AsyncReadManagerRequestMetric](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md).TimeInQueueMicroseconds

## Declaration

```csharp
public double TimeInQueueMicroseconds;
```

### Description

The amount of time the read request waited in the AsyncReadManager queue, in microseconds.

For read requests that were actively reading or had already finished when this metrics record was created, the time reported is the total time spent in the queue.
For pending requests still waiting in the queue, the time reported is the time spent in the queue so far.
