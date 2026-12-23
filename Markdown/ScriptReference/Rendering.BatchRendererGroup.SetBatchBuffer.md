---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.SetBatchBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.SetBatchBuffer.html"
source_sha256: a899b78cd56cf061b33cfeb230099be3d70a6bc09cad205bf3206ca2e9e3f042
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).SetBatchBuffer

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

Change the `GraphicsBuffer` associated with the given batch.
