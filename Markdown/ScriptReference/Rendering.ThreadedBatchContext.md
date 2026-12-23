---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ThreadedBatchContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ThreadedBatchContext.html"
source_sha256: f2cd781733d7538a8df43d81d18cac51221ffeebd02666c7f8bcb238f809eeee
---

# ThreadedBatchContext

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Thread-safe and Burst-safe API for interacting with a [BatchRendererGroup](Rendering.BatchRendererGroup.md) from Burst jobs.

### Properties

| Property | Description |
| --- | --- |
| [batchRendererGroup](Rendering.ThreadedBatchContext-batchRendererGroup.md) | An internal handle to the BatchRendererGroup object that created this threaded context. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddBatch](Rendering.ThreadedBatchContext.AddBatch.md) | Thread-safe alias for BatchRendererGroup.AddBatch. |
| [RemoveBatch](Rendering.ThreadedBatchContext.RemoveBatch.md) | Thread-safe alias for BatchRendererGroup.RemoveBatch. |
| [SetBatchBuffer](Rendering.ThreadedBatchContext.SetBatchBuffer.md) | Change the GraphicsBuffer associated with the given batch. Thread-safe alias for BatchRendererGroup.SetBatchBuffer. |
