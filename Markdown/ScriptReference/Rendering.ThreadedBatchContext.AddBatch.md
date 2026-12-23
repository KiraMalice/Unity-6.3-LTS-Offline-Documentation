---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ThreadedBatchContext.AddBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ThreadedBatchContext.AddBatch.html"
source_sha256: 8605bf30de4fae398d1c71fe10b11ca1400d1d507587a65e73dcde33c4afd719
---

# [ThreadedBatchContext](Rendering.ThreadedBatchContext.md).AddBatch

## Declaration

```csharp
public Rendering.BatchID AddBatch(NativeArray<MetadataValue> batchMetadata,
GraphicsBufferHandle buffer);
```

## Declaration

```csharp
public Rendering.BatchID AddBatch(NativeArray<MetadataValue> batchMetadata,
GraphicsBufferHandle buffer,
uint bufferOffset,
uint windowSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| batchMetadata | Metadata properties for this batch. |
| buffer | The `GraphicsBufferHandle` of the `GraphicsBuffer` associated with this batch. |
| bufferOffset | Offset of the buffer to be bound. Defaults to zero (start of the buffer). |
| windowSize | Amount of data in the buffer to be bound, starting from the bufferOffset value. Defaults to zero. If this is a constant buffer, this value must be less or equal to [SystemInfo.maxConstantBufferSize]. |

### Returns

**BatchID**
ID of the batch that Unity creates.

### Description

Thread-safe alias for [BatchRendererGroup.AddBatch](Rendering.BatchRendererGroup.AddBatch.md).
