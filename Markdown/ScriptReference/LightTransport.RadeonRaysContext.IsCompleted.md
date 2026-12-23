---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.IsCompleted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.IsCompleted.html"
source_sha256: 9c0a9e311ba2ff243876f1a3f4e77e0d3191b86feaa7dcc2cd8648c3d28f9556
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).IsCompleted

## Declaration

```csharp
public bool IsCompleted(LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the event to query. |

### Returns

**bool**
True if the asynchronous operation has completed.

### Description

Returns true if the asynchronous operation completed.

This method returns immediately and does not wait for the operation to complete. Use Flush to force the device implementation to start processing commands. Use [IDeviceContext.Wait](LightTransport.IDeviceContext.Wait.md) to busy-wait for a specific event.

```csharp
using System.Threading;
using Unity.Collections;
using UnityEngine;
using UnityEngine.LightTransport;

IDeviceContext ctx = new RadeonRaysContext();
ctx.Initialize();
uint length = 8;
var input = new NativeArray<byte>((int)length, Allocator.Persistent);
for (int i = 0; i < length; ++i)
{
    input[i] = (byte)i;
}
var output = new NativeArray<byte>((int)length, Allocator.Persistent);
BufferID id = ctx.CreateBuffer(length, 1);
var writeEvent = ctx.CreateEvent();
ctx.WriteBuffer(id.Slice<byte>(), input, writeEvent);
var readEvent = ctx.CreateEvent();
ctx.ReadBuffer(id.Slice<byte>(), output, readEvent);
bool flushOk = ctx.Flush();
Assert.IsTrue(flushOk);
input.Dispose();
var watchDogTimeout = Time.realtimeSinceStartup + 5.0f;
while (!ctx.IsCompleted(readEvent))
{
    Thread.Sleep(10);
    if (Time.realtimeSinceStartup > watchDogTimeout)
        Assert.IsTrue(false, "watchdog timeout");
}

// The event has completed.
ctx.DestroyEvent(readEvent);
ctx.DestroyEvent(writeEvent);

ctx.DestroyBuffer(id);
for (int i = 0; i < length; ++i)
    Assert.AreEqual((byte)i, output[i]);
output.Dispose();
ctx.Dispose();
```

How to check if an asynchronous operation has completed.
