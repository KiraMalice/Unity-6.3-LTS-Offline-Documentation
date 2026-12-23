---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.html"
source_sha256: c0a033622635922341205575ca4dbc906ea00bb6a215e06b7e4f660499650557
---

# AsyncReadManagerRequestMetric

struct in
Unity.IO.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Metrics for an individual read request.

Get metrics records by calling AsyncReadManager.GetMetrics.

### Properties

| Property | Description |
| --- | --- |
| [AssetName](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.AssetName.md) | The name of the asset being read. |
| [AssetTypeId](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.AssetTypeId.md) | The type ID of the asset being read in the read request. |
| [BatchReadCount](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.BatchReadCount.md) | The number of batch read commands contained in the read request. |
| [CurrentBytesRead](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.CurrentBytesRead.md) | Total number of bytes of the read request read so far. |
| [FileName](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.FileName.md) | The filename the read request is reading from. |
| [IsBatchRead](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.IsBatchRead.md) | Returns whether this read request contained batch read commands. |
| [OffsetBytes](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.OffsetBytes.md) | The offset of the read request from the start of the file, in bytes. |
| [PriorityLevel](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.PriorityLevel.md) | The priority level of the read request. |
| [ReadType](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.ReadType.md) | The read type (sync or async) of the read request. |
| [RequestTimeMicroseconds](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.RequestTimeMicroseconds.md) | The time at which the read request was made, in microseconds elapsed since application startup. |
| [SizeBytes](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.SizeBytes.md) | The size of the read request, in bytes. |
| [State](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.State.md) | The state of the read request at the time of retrieving the metrics. |
| [Subsystem](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.Subsystem.md) | The Subsystem tag assigned to the read operation. |
| [TimeInQueueMicroseconds](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.TimeInQueueMicroseconds.md) | The amount of time the read request waited in the AsyncReadManager queue, in microseconds. |
| [TotalTimeMicroseconds](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.TotalTimeMicroseconds.md) | The total time in microseconds from the read request being added until its completion, or the time of metrics retrieval, depending whether the read has completed or not. |
