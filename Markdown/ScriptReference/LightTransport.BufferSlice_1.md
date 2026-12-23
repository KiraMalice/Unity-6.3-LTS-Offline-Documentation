---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.BufferSlice_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.BufferSlice_1.html"
source_sha256: b6e5f9eac0c676883e6e5ca5eee65d4ad2388d0490eb3c133b722872db9b0ffe
---

# BufferSlice<T0>

struct in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

Represents a typed view into a portion of a device buffer, enabling efficient memory management and type-safe buffer operations.

Unity uses the BufferSlice struct to split one large buffer allocation into smaller buffers, each with explicit types. This provides efficient memory management by allowing multiple logical buffers to share a single physical allocation while maintaining type safety.  
  
BufferSlice is commonly used with:

- [IDeviceContext.ReadBuffer](LightTransport.IDeviceContext.ReadBuffer.md) and [IDeviceContext.WriteBuffer](LightTransport.IDeviceContext.WriteBuffer.md) for data transfers.
- [IProbeIntegrator](LightTransport.IProbeIntegrator.md) methods for input/output buffer specifications.
- Memory-efficient batching of related data structures.

The slice maintains a reference to the underlying [BufferID](LightTransport.BufferID.md) and specifies an offset measured in elements of type T.

```csharp
// Create a large buffer for multiple data types
BufferID sharedBuffer = context.CreateBuffer(1000, sizeof(float));

// Create different views into the same buffer
var floatSlice = new BufferSlice<float>(sharedBuffer, 0);    // Elements 0-499
var vectorSlice = new BufferSlice<Vector3>(sharedBuffer, 500); // Elements 500-998

// Write data through different slices
var floatData = new NativeArray<float>(500, Allocator.Temp);
var vectorData = new NativeArray<Vector3>(166, Allocator.Temp);

context.WriteBuffer(floatSlice, floatData);
context.WriteBuffer(vectorSlice, vectorData);
```

### Properties

| Property | Description |
| --- | --- |
| [Id](LightTransport.BufferSlice_1.Id.md) | Buffer ID. |
| [Offset](LightTransport.BufferSlice_1.Offset.md) | The number of elements to offset, measured from the beginning of the buffer. The value must not exceed the end of the buffer allocation. |

### Constructors

| Constructor | Description |
| --- | --- |
| [BufferSlice\_1](LightTransport.BufferSlice_1-ctor.md) | Construct a new BufferSlice struct by defining an offset from the beginning of a buffer. The buffer is defined by the BufferID. |

### Public Methods

| Method | Description |
| --- | --- |
| [SafeReinterpret](LightTransport.BufferSlice_1.SafeReinterpret.md) | Reinterpret the slice as having a different data type (type punning), performing checks to ensure the reinterpret is valid. |
| [UnsafeReinterpret](LightTransport.BufferSlice_1.UnsafeReinterpret.md) | Reinterpret the slice as having a different data type (type punning), but does not check if the reinterpret is valid. |
