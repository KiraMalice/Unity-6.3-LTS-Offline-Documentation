---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IDeviceContext.WriteBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IDeviceContext.WriteBuffer.html"
source_sha256: b65d401473f95f83615125c0060ea73fdc88ff6ad4127fc421a93a567e074c27
---

# [IDeviceContext](LightTransport.IDeviceContext.md).WriteBuffer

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
| dst | The buffer slice specifying the destination on the device. |
| src | The source array in CPU memory. Must remain valid until the operation completes. |
| id | Optional event ID to track completion of the write operation. |

### Description

Asynchronously copies data from host memory to a device buffer.

Initiates an asynchronous transfer of data from host memory to device memory. The method returns immediately after enqueuing the operation. Use Flush to ensure the operation begins executing, then use Wait or IsCompleted with the provided event to determine when the transfer is complete.  
  
The source [NativeArray<T0>](Unity.Collections.NativeArray_1.md) must remain allocated and unchanged until the write operation completes, as indicated by the event.  
  
**Warning:** [EventID](LightTransport.EventID.md) instances are single-use. Do not reuse an event that has been passed to this method.

```csharp
// Prepare data and write to buffer
using var inputData = new NativeArray<float>(512, Allocator.Persistent);
for (int i = 0; i < inputData.Length; i++)
    inputData[i] = i * 0.5f;

var writeEvent = context.CreateEvent();
context.WriteBuffer(bufferSlice, inputData, writeEvent);
context.Flush();

// Wait for write to complete before using the buffer
context.Wait(writeEvent);
context.DestroyEvent(writeEvent);
```
