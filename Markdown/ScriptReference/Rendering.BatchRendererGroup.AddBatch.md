---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.AddBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.AddBatch.html"
source_sha256: e2106077f90b00ffafa0fdef873c9201dfbe61efab8defd341238641a1899f6d
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).AddBatch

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
| batchMetadata | The metadata properties for this batch. |
| buffer | The `GraphicsBufferHandle` of the `GraphicsBuffer` associated with this batch. |
| bufferOffset | The offset amount of the data to bound within the Uniform Buffer Object (UBO). This value defaults to zero, which is the start of the buffer. If this is a constant buffer, this value must be an integer multiple of [BatchRendererGroup.GetConstantBufferOffsetAlignment](Rendering.BatchRendererGroup.GetConstantBufferOffsetAlignment.md). |
| windowSize | Amount of data in the buffer to be bound, starting from the bufferOffset value. Defaults to zero. If this is a constant buffer, this value must be less or equal to [BatchRendererGroup.GetConstantBufferMaxWindowSize](Rendering.BatchRendererGroup.GetConstantBufferMaxWindowSize.md). |

### Returns

**BatchID**
ID of the batch Unity has created.

### Description

Create a draw command batch that shares a single set of metadata values and a single `GraphicsBuffer`.

Every buffer you pass in to this method must have the correct buffer target for the active graphics API.
Use the BatchRendererGroup.BatchBufferTarget query to find out which buffer target you should use.
If the target is [BatchBufferTarget.RawBuffer](Rendering.BatchBufferTarget.RawBuffer.md) then both bufferOffset and windowSize must be zero
If the target is [BatchBufferTarget.ConstantBuffer](Rendering.BatchBufferTarget.ConstantBuffer.md), then bufferOffset must be an integer multiple of the [BatchRendererGroup.GetConstantBufferOffsetAlignment](Rendering.BatchRendererGroup.GetConstantBufferOffsetAlignment.md) value (zero allowed), and windowSize must be less than or equal to the [BatchRendererGroup.GetConstantBufferMaxWindowSize](Rendering.BatchRendererGroup.GetConstantBufferMaxWindowSize.md) value. The combined value of bufferOffset and windowSize must be less than or equal to the size of the ConstantBuffer.
