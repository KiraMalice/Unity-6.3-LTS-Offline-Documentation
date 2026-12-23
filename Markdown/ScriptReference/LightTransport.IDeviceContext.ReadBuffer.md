---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IDeviceContext.ReadBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IDeviceContext.ReadBuffer.html"
source_sha256: fff8324cd3811e934584aeac9f2c88e0cd681a667b9b8ac0c96e60081885898e
---

# [IDeviceContext](LightTransport.IDeviceContext.md).ReadBuffer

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
| src | The buffer slice specifying the source data on the device. |
| dst | The destination array in CPU memory. Must remain valid until the operation completes. |
| id | Optional event ID to track completion of the read operation. |

### Description

Asynchronously copies data from a device buffer to host memory.

Initiates an asynchronous transfer of data from device memory to host memory. The method returns immediately after enqueuing the operation. Use Flush to ensure the operation begins executing, then use Wait or IsCompleted with the provided event to determine when the transfer is complete.  
  
The destination [NativeArray<T0>](Unity.Collections.NativeArray_1.md) must remain allocated and unchanged until the read operation completes, as indicated by the event.  
  
**Warning:** [EventID](LightTransport.EventID.md) instances are single-use. Do not reuse an event that has been passed to this method.

```csharp
// Read data from buffer with event tracking
using var outputData = new NativeArray<int>(1024, Allocator.Persistent);
var readEvent = context.CreateEvent();
context.ReadBuffer(bufferSlice, outputData, readEvent);

// Start execution and wait for completion
context.Flush();
bool success = context.Wait(readEvent);
Assert.IsTrue(success);

context.DestroyEvent(readEvent);
// outputData now contains the buffer contents
```
