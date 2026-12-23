---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.DestroyBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.DestroyBuffer.html"
source_sha256: 579099ebf57cd90f57b620cb5e8fadf18ed6c7f97692fa8cb5bae6d14d966788
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).DestroyBuffer

## Declaration

```csharp
public void DestroyBuffer(LightTransport.BufferID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the buffer to destroy. |

### Description

Destroy the buffer with the given ID.

```csharp
using UnityEngine.LightTransport;

IDeviceContext ctx = new RadeonRaysContext();
ctx.Initialize();
const int sizeInBytes = 4;
var bufferID = ctx.CreateBuffer(sizeInBytes);
ctx.DestroyBuffer(bufferID);
ctx.Dispose();
```

How to destroy a buffer.
