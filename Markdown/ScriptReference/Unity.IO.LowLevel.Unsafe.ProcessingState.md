---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ProcessingState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ProcessingState.html"
source_sha256: ba2163ccbefc8bb69fcba31af0575bb6d7059e2bf940ea45b7fc6f0a174910ae
---

# ProcessingState

enumeration

## Declaration

```csharp

```

### Description

The state of the read request at the time of retrieval of [AsyncReadManagerMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.md).

### Properties

| Property | Description |
| --- | --- |
| [Unknown](Unity.IO.LowLevel.Unsafe.ProcessingState.Unknown.md) | The read request status was unknown. |
| [InQueue](Unity.IO.LowLevel.Unsafe.ProcessingState.InQueue.md) | The read request was waiting in the queue to be read. |
| [Reading](Unity.IO.LowLevel.Unsafe.ProcessingState.Reading.md) | The read request was in the process of being read. |
| [Completed](Unity.IO.LowLevel.Unsafe.ProcessingState.Completed.md) | The read request had fully completed. |
| [Failed](Unity.IO.LowLevel.Unsafe.ProcessingState.Failed.md) | The read request had failed before completion. |
| [Canceled](Unity.IO.LowLevel.Unsafe.ProcessingState.Canceled.md) | The read was canceled before completion. |
