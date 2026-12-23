---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.WriteBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.WriteBuffer.html"
source_sha256: bbc0a69a90659c3ff37bc0b9bdf2575bcf7f99cd28490434445666340e90d8a4
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).WriteBuffer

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

This is an asynchronous operation. Pass an [EventID](LightTransport.EventID.md) created with [IDeviceContext.CreateEvent](LightTransport.IDeviceContext.CreateEvent.md) to track the completion status, if desired. The WriteBuffer method returns immediately after enqueuing the command in the context.  
  
**Note:** [EventID](LightTransport.EventID.md) is single-use. Once an [EventID](LightTransport.EventID.md) has been passed to this function, it may not be passed to subsequent [IDeviceContext.WriteBuffer](LightTransport.IDeviceContext.WriteBuffer.md) or [IDeviceContext.ReadBuffer](LightTransport.IDeviceContext.ReadBuffer.md) calls. Doing so will result in undefined behavior.

```csharp
using Unity.Collections;
using UnityEngine;
using UnityEngine.LightTransport;

IDeviceContext ctx = new RadeonRaysContext();
ctx.Initialize();
uint length = 8;
var input = new NativeArray<byte>((int)length, Allocator.Persistent);
for (int i = 0; i < length; ++i)
    input[i] = (byte)i;
BufferID id = ctx.CreateBuffer(8);
var writeEvent = ctx.CreateEvent();
ctx.WriteBuffer(id.Slice<byte>(), input, writeEvent);
bool flushOk = ctx.Flush();
Assert.IsTrue(flushOk);
bool eventOk = ctx.Wait(writeEvent);
Assert.IsTrue(eventOk);
ctx.DestroyEvent(writeEvent);

// The contents of the input buffer has now been transferred into the buffer allocated by the context.

input.Dispose();
ctx.DestroyBuffer(id);
ctx.Dispose();
```
