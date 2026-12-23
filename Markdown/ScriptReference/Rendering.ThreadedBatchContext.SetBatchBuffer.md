---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ThreadedBatchContext.SetBatchBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ThreadedBatchContext.SetBatchBuffer.html"
source_sha256: f8f1b9615e97adca05710a8a26fee7f14a4faf9150e780f90156a2050fdcfc9c
---

# [ThreadedBatchContext](Rendering.ThreadedBatchContext.md).SetBatchBuffer

## Declaration

```csharp
public void SetBatchBuffer(Rendering.BatchID batchID,
GraphicsBufferHandle buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| batchID | Unity changes the batch with this ID. |
| buffer | The `GraphicsBufferHandle` of the `GraphicsBuffer` to be associated with the batch. |

### Description

Change the `GraphicsBuffer` associated with the given batch. Thread-safe alias for [BatchRendererGroup.SetBatchBuffer](Rendering.BatchRendererGroup.SetBatchBuffer.md).
