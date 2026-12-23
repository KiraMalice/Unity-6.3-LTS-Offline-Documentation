---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.Flush.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.Flush.html"
source_sha256: a47c22c4cca83afc3148900f51b0455688faf313597c909ca03a99e34eb7cdef
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).Flush

## Declaration

```csharp
public bool Flush();
```

### Returns

**bool**
True if the flush was successful.

### Description

Flush the device context.

Start execution of the enqueued operations on the device. On some platforms the underlying implementation or driver flushes automatically, on others it is up to the user to call Flush. The Flush method returns immediately.

```csharp
using Unity.Collections;
using UnityEngine;
using UnityEngine.LightTransport;

IDeviceContext ctx = new RadeonRaysContext();
ctx.Initialize();
const int sizeInBytes = 4;
var bufferID = ctx.CreateBuffer(sizeInBytes);
using var results = new NativeArray<float>(1, Allocator.Temp);
var readEvent = ctx.CreateEvent();
ctx.ReadBuffer(bufferID.Slice<float>(), results, readEvent);
ctx.Flush();
ctx.Wait(readEvent);
ctx.DestroyEvent(readEvent);
ctx.DestroyBuffer(bufferID);
ctx.Dispose();
```

How to use Flush.
