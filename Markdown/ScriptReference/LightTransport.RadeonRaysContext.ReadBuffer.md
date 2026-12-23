---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.ReadBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.ReadBuffer.html"
source_sha256: 37ab95093d5c6fe0e45a344bd1c6610d29493fb2f48c59c6852d2d77dfc17b97
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).ReadBuffer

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

The memory that the [BufferSlice<T0>](LightTransport.BufferSlice_1.md) points to can be transferred into a [NativeArray<T0>](Unity.Collections.NativeArray_1.md). This is an asynchronous operation. Pass an [EventID](LightTransport.EventID.md) created with [IDeviceContext.CreateEvent](LightTransport.IDeviceContext.CreateEvent.md) to track the completion status, if desired. This method returns immediately after enqueuing the command in the context.  
  
**Note:** [EventID](LightTransport.EventID.md) is single-use. Once an [EventID](LightTransport.EventID.md) has been passed to this function, it may not be passed to subsequent [IDeviceContext.WriteBuffer](LightTransport.IDeviceContext.WriteBuffer.md) or [IDeviceContext.ReadBuffer](LightTransport.IDeviceContext.ReadBuffer.md) calls. Doing so will result in undefined behavior.

```csharp
using Unity.Collections;
using UnityEngine.LightTransport;

IDeviceContext ctx = new RadeonRaysContext();
ctx.Initialize();
uint length = 8;
var input = new NativeArray<byte>((int)length, Allocator.Persistent);
for (int i = 0; i < length; ++i)
    input[i] = (byte)i;
var output = new NativeArray<byte>((int)length, Allocator.Persistent);
BufferID id = ctx.CreateBuffer(8);
var writeEvent = ctx.CreateEvent();
ctx.WriteBuffer(id.Slice<byte>(), input, writeEvent);
var readEvent = ctx.CreateEvent();
ctx.ReadBuffer(id.Slice<byte>(), output, readEvent);
bool flushOk = ctx.Flush();
Assert.IsTrue(flushOk);
bool eventOk = ctx.Wait(writeEvent);
Assert.IsTrue(eventOk);

// Contents of the buffer is now available in the CPU side memory array output.

input.Dispose();
Assert.IsTrue(ctx.IsCompleted(readEvent));
ctx.DestroyEvent(readEvent);
ctx.DestroyEvent(writeEvent);
ctx.DestroyBuffer(id);
for (int i = 0; i < length; ++i)
    Assert.AreEqual((byte)i, output[i]);
output.Dispose();
ctx.Dispose();
```

How to read back a buffer.
