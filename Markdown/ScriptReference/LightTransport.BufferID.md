---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.BufferID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.BufferID.html"
source_sha256: 7d061cac9ccf07aad9de2fe3fa3f605dd575c7f2a22329501d68044a316688e7
---

# BufferID

struct in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

Unique identifier to a memory buffer in device.

BufferID serves as an opaque handle to memory buffers allocated through [IDeviceContext.CreateBuffer](LightTransport.IDeviceContext.CreateBuffer.md). The buffer can reside in CPU memory, GPU memory, or unified memory, depending on the implementation.  
  
 The BufferID abstracts the underlying memory management details and provides a unified interface for:

- Cross-platform memory allocation.
- Memory lifetime management.
- Type-safe buffer operations through BufferSlice.

BufferIDs must be explicitly destroyed using [IDeviceContext.DestroyBuffer](LightTransport.IDeviceContext.DestroyBuffer.md) to prevent memory leaks.

```csharp
// Create buffers for different data types
BufferID vertexBuffer = context.CreateBuffer(1000, 12); // 1000 Vector3s
BufferID resultBuffer = context.CreateBuffer(64, 108);  // 64 SphericalHarmonicsL2

// Create typed slices for safe operations
var vertices = new BufferSlice<Vector3>(vertexBuffer, 0);
var results = new BufferSlice<SphericalHarmonicsL2>(resultBuffer, 0);

// Use buffers with integrator operations
integrator.Prepare(context, world, vertices, 0.1f, 2);
var result = integrator.IntegrateDirectRadiance(
    context, 0, 64, 1024, false, results);

// Cleanup - important to prevent memory leaks
context.DestroyBuffer(vertexBuffer);
context.DestroyBuffer(resultBuffer);
```

### Properties

| Property | Description |
| --- | --- |
| [Value](LightTransport.BufferID.Value.md) | The underlying buffer identifier value. |

### Constructors

| Constructor | Description |
| --- | --- |
| [BufferID](LightTransport.BufferID-ctor.md) | Create a new BufferID. |

### Public Methods

| Method | Description |
| --- | --- |
| [Slice](LightTransport.BufferID.Slice.md) | Constructs a typed slice from the BufferID. |
