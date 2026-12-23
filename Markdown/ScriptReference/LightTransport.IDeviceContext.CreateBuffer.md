---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IDeviceContext.CreateBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IDeviceContext.CreateBuffer.html"
source_sha256: f3749a9b4a2f88a25624126e285d5241d5241feffbae3338b86539977ae4b92f
---

# [IDeviceContext](LightTransport.IDeviceContext.md).CreateBuffer

## Declaration

```csharp
public LightTransport.BufferID CreateBuffer(ulong count,
ulong stride);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | Number of elements in the buffer. |
| stride | Size of each element in bytes. |

### Returns

**BufferID**
Unique identifier for the newly created buffer.

### Description

Allocates a new buffer on the device with the specified element count and stride.

Creates a buffer that can store the specified number of elements, each with the given stride (size in bytes). The actual memory allocation may occur in CPU memory, GPU memory, or unified memory depending on the hardware platform and implementation.  
  
The returned [BufferID](LightTransport.BufferID.md) can be used to create typed BufferSlice objects for reading and writing data.  
  
**Note:** Buffers must be destroyed using DestroyBuffer to avoid memory leaks.

```csharp
// Create a buffer for 1000 integers
BufferID bufferId = context.CreateBuffer(1000, sizeof(int));
var intSlice = new BufferSlice<int>(bufferId, 0);

// Create a buffer for 500 Vector3 structures
BufferID vectorBuffer = context.CreateBuffer(500, 12); // size is 3 floats * 4 bytes
var vectorSlice = new BufferSlice<Vector3>(vectorBuffer, 0);
```
