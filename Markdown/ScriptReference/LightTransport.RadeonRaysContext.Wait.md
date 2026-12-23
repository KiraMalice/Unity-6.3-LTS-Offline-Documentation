---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.Wait.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.Wait.html"
source_sha256: eda33b94efef0b9df3a99687b6c4959797e239de889b87a3e59f71d40dc25018
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).Wait

## Declaration

```csharp
public bool Wait(LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the event. |

### Returns

**bool**
Returns true of the event completed successfully.

### Description

Wait for an asynchronous event.

This is a blocking method which stalls the current CPU thread until the operation represented by the EventID is complete. Adding a stall can have a significant performance impact during regular execution. To avoid stalls, call [IDeviceContext.Wait](LightTransport.IDeviceContext.Wait.md) at the end of your sequence of operations.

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
var output = new NativeArray<byte>((int)length, Allocator.Persistent);
BufferID id = ctx.CreateBuffer(length, 1);
var writeEvent = ctx.CreateEvent();
ctx.WriteBuffer(id.Slice<byte>(), input, writeEvent);
var readEvent = ctx.CreateEvent();
ctx.ReadBuffer(id.Slice<byte>(), output, readEvent);
bool flushOk = ctx.Flush();
Debug.Assert(flushOk);
bool eventOk = ctx.Wait(writeEvent);
Debug.Assert(eventOk);

// The event has completed.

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

How to use Wait.
