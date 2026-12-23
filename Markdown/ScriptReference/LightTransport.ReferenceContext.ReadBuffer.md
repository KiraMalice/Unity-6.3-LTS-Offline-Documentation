---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.ReadBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.ReadBuffer.html"
source_sha256: c2d1f331eb0d07020700741232b43fffeff2eb15363e5d97eac1d503da115a91
---

# [ReferenceContext](LightTransport.ReferenceContext.md).ReadBuffer

## Declaration

```csharp
public void ReadBuffer(BufferSlice<T> src,
NativeArray<T> dst);
```

## Declaration

```csharp
public void ReadBuffer(BufferSlice<T> src,
NativeArray<T> dst,
LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The buffer slice to read from. |
| dst | The array in the CPU memory that the contents of the buffer should be written to. The array must remain valid until the read operation is complete. Related content: [IDeviceContext.Wait](LightTransport.IDeviceContext.Wait.md). |
| id | The ID of the event to use to track completion of the read. |

### Description

Read contents of a buffer from the context.

The memory that the buffer slice points to can be transferred into a [NativeArray<T0>](Unity.Collections.NativeArray_1.md). On the reference context this method is equivalent to [ReferenceContext.GetNativeArray](LightTransport.ReferenceContext.GetNativeArray.md) because they both finish the read immediately without the need for synchronization.  
  
**Note:** [EventID](LightTransport.EventID.md) is single-use. Once an [EventID](LightTransport.EventID.md) has been passed to this function, it may not be passed to subsequent [IDeviceContext.WriteBuffer](LightTransport.IDeviceContext.WriteBuffer.md) or [IDeviceContext.ReadBuffer](LightTransport.IDeviceContext.ReadBuffer.md) calls. Doing so will result in undefined behavior.
