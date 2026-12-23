---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IDeviceContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IDeviceContext.html"
source_sha256: 71a7a29ff1e48e16906c987961678907f762aa0e4dee4e5a3522c143b265a07f
---

# IDeviceContext

interface in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

Provides an abstraction layer for memory management, synchronization, and compute operations across different devices.

The IDeviceContext interface abstracts memory, synchronization, and compute operations for different compute devices such as CPU and GPU. It enables implementation-agnostic code while providing access to device-specific optimizations.  
  
Unity provides concrete implementations of this interface including:
- UnityEngine.LightTransport.RadeonRaysContext for GPU-accelerated operations using OpenCL 1.2.  
  
The interface manages buffer allocation, asynchronous operations through events, and data transfer between host and device memory.

```csharp
// Create and initialize a device context
using var context = new RadeonRaysContext();
bool initialized = context.Initialize();
Assert.IsTrue(initialized, "Failed to initialize context");

// Create a buffer and perform read/write operations
BufferID bufferId = context.CreateBuffer(1024, sizeof(int));
var bufferSlice = new BufferSlice<int>(bufferId, 0);

// Write data asynchronously
using var inputData = new NativeArray<int>(1024, Allocator.Persistent);
for (int i = 0; i < inputData.Length; i++)
    inputData[i] = i;

var writeEvent = context.CreateEvent();
context.WriteBuffer(bufferSlice, inputData, writeEvent);

// Read data back
using var outputData = new NativeArray<int>(1024, Allocator.Persistent);
var readEvent = context.CreateEvent();
context.ReadBuffer(bufferSlice, outputData, readEvent);

// Flush and wait for completion
context.Flush();
context.Wait(readEvent);

// Cleanup
context.DestroyEvent(writeEvent);
context.DestroyEvent(readEvent);
context.DestroyBuffer(bufferId);
```

### Public Methods

| Method | Description |
| --- | --- |
| [CreateBuffer](LightTransport.IDeviceContext.CreateBuffer.md) | Allocates a new buffer on the device with the specified element count and stride. |
| [CreateEvent](LightTransport.IDeviceContext.CreateEvent.md) | Creates a synchronization event for tracking asynchronous operations. |
| [DestroyBuffer](LightTransport.IDeviceContext.DestroyBuffer.md) | Destroy the buffer with the given ID. |
| [DestroyEvent](LightTransport.IDeviceContext.DestroyEvent.md) | Destroy the event with the given ID. You should call this to free temporary resources associated with an event. Attempting to use the event after it has been destroyed, for example using IDeviceContext.Wait or IDeviceContext.IsCompleted will result in undefined behavior. |
| [Flush](LightTransport.IDeviceContext.Flush.md) | Initiates execution of all enqueued operations on the device. |
| [Initialize](LightTransport.IDeviceContext.Initialize.md) | Initialize. |
| [IsCompleted](LightTransport.IDeviceContext.IsCompleted.md) | Returns true if the asynchronous operation completed. |
| [ReadBuffer](LightTransport.IDeviceContext.ReadBuffer.md) | Asynchronously copies data from a device buffer to host memory. |
| [Wait](LightTransport.IDeviceContext.Wait.md) | Wait for an asynchronous event. |
| [WriteBuffer](LightTransport.IDeviceContext.WriteBuffer.md) | Asynchronously copies data from host memory to a device buffer. |
