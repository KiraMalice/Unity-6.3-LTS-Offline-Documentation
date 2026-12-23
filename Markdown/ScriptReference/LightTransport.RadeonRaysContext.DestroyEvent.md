---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.DestroyEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.DestroyEvent.html"
source_sha256: 94cb4544c6b89bda57b9d3b69b78c5489dca18c41a25dca07e2973baee005495
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).DestroyEvent

## Declaration

```csharp
public void DestroyEvent(LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the event to destroy. |

### Description

Destroy the event with the given ID. You should call this to free temporary resources associated with an event. Attempting to use the event after it has been destroyed, for example using [IDeviceContext.Wait](LightTransport.IDeviceContext.Wait.md) or [IDeviceContext.IsCompleted](LightTransport.IDeviceContext.IsCompleted.md) will result in undefined behavior.

```csharp
using Unity.Collections;
using UnityEngine;
using UnityEngine.LightTransport;

// Create context.
using var ctx = new RadeonRaysContext();
ctx.Initialize();

// Create buffer.
BufferID buffer = ctx.CreateBuffer(sizeof(int) * 8, sizeof(int));
using var array = new NativeArray<int>(8, Allocator.Persistent, NativeArrayOptions.ClearMemory);

// Write to buffer and wait for completion.
EventID evt = ctx.CreateEvent();
ctx.WriteBuffer(buffer.Slice<int>(), array, evt);
var flushOk = ctx.Flush();
Assert.IsTrue(flushOk);
var waitOk = ctx.Wait(evt);
Assert.IsTrue(waitOk);

// Cleanup. After this point, we may no longer use `evt`.
ctx.DestroyEvent(evt);
ctx.DestroyBuffer(buffer);
```

Proper usage of DestroyEvent.
