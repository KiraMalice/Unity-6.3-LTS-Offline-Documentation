---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.WriteBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.WriteBuffer.html"
source_sha256: fff884be2ad1a27374d352fea44300abe30a896ff0e5ea3f1d2f2afe803a2a67
---

# [ReferenceContext](LightTransport.ReferenceContext.md).WriteBuffer

## Declaration

```csharp
public void WriteBuffer(BufferSlice<T> dst,
NativeArray<T> src);
```

## Declaration

```csharp
public void WriteBuffer(BufferSlice<T> dst,
NativeArray<T> src,
LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dst | The buffer slice to write to. |
| src | The array in the CPU memory that should be written to the buffer. The array must remain valid until the write operation is complete. |
| id | The ID of the event to use to track completion of the write. |

### Description

Write data into the memory buffer allocated by the context.

The [ReferenceContext](LightTransport.ReferenceContext.md) implementation of the WriteBuffer method is blocking and returns immediately after writing data into the underlying NativeArray.  
  
**Note:** [EventID](LightTransport.EventID.md) is single-use. Once an [EventID](LightTransport.EventID.md) has been passed to this function, it may not be passed to subsequent [IDeviceContext.WriteBuffer](LightTransport.IDeviceContext.WriteBuffer.md) or [IDeviceContext.ReadBuffer](LightTransport.IDeviceContext.ReadBuffer.md) calls. Doing so will result in undefined behavior.
