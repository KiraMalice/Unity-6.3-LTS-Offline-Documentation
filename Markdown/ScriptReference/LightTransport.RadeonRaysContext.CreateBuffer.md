---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.CreateBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.CreateBuffer.html"
source_sha256: 62c66150efdcbd143ad835bb235ef4e70512f3bdb190747cbb99d954f5a39d0f
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).CreateBuffer

## Declaration

```csharp
public LightTransport.BufferID CreateBuffer(ulong count,
ulong stride);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | Number of elements in the buffer. |
| stride | Stride of the buffer in bytes. |

### Returns

**BufferID**
ID of the newly created buffer.

### Description

Create a new buffer for a number of elements with a given stride.

```csharp
using UnityEngine.LightTransport;

IDeviceContext ctx = new RadeonRaysContext();
ctx.Initialize();
const int numberOfElements = 4;
const int strideInBytes = 4;
var bufferID = ctx.CreateBuffer(numberOfElements, strideInBytes);
ctx.DestroyBuffer(bufferID);
ctx.Dispose();
```

How to create a buffer.
