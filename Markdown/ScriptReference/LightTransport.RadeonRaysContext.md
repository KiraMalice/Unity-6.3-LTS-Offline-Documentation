---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.html"
source_sha256: b95d6849dd38010c3e546d450358a679886238541baf8e71099c9f42ddaff95d
---

# RadeonRaysContext

class in
UnityEngine.LightTransport

  

Implements interfaces:[IDeviceContext](LightTransport.IDeviceContext.md)

## Declaration

```csharp

```

### Description

[RadeonRaysContext](LightTransport.RadeonRaysContext.md) implements the [IDeviceContext](LightTransport.IDeviceContext.md) interface. It uses the RadeonRays SDK for ray-triangle intersection testing and the OpenCL 1.2 API for computations.

### Constructors

| Constructor | Description |
| --- | --- |
| [RadeonRaysContext](LightTransport.RadeonRaysContext-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateBuffer](LightTransport.RadeonRaysContext.CreateBuffer.md) | Create a new buffer for a number of elements with a given stride. |
| [CreateEvent](LightTransport.RadeonRaysContext.CreateEvent.md) | Creates a new event. |
| [DestroyBuffer](LightTransport.RadeonRaysContext.DestroyBuffer.md) | Destroy the buffer with the given ID. |
| [DestroyEvent](LightTransport.RadeonRaysContext.DestroyEvent.md) | Destroy the event with the given ID. You should call this to free temporary resources associated with an event. Attempting to use the event after it has been destroyed, for example using IDeviceContext.Wait or IDeviceContext.IsCompleted will result in undefined behavior. |
| [Dispose](LightTransport.RadeonRaysContext.Dispose.md) | Dispose. |
| [Flush](LightTransport.RadeonRaysContext.Flush.md) | Flush the device context. |
| [Initialize](LightTransport.RadeonRaysContext.Initialize.md) | Initialize the device context. |
| [IsCompleted](LightTransport.RadeonRaysContext.IsCompleted.md) | Returns true if the asynchronous operation completed. |
| [ReadBuffer](LightTransport.RadeonRaysContext.ReadBuffer.md) | Read contents of a buffer from the context. |
| [Wait](LightTransport.RadeonRaysContext.Wait.md) | Wait for an asynchronous event. |
| [WriteBuffer](LightTransport.RadeonRaysContext.WriteBuffer.md) | Write data into the memory buffer allocated by the context. |
