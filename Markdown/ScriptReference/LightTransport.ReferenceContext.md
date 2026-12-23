---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.html"
source_sha256: 71eece8758708f434065d0edc6c75819a8d50c2cb6c5d69a424c59e0a14434b2
---

# ReferenceContext

class in
UnityEngine.LightTransport

  

Implements interfaces:[IDeviceContext](LightTransport.IDeviceContext.md)

## Declaration

```csharp

```

### Description

The [ReferenceContext](LightTransport.ReferenceContext.md) implements the [IDeviceContext](LightTransport.IDeviceContext.md) interface.

The implementation favors correctness and simplicity over performance. It runs on CPU without multithreading, asynchronous execution or any other optimizations. The class is meant for debugging and is not intended for production use.

### Constructors

| Constructor | Description |
| --- | --- |
| [ReferenceContext](LightTransport.ReferenceContext-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateBuffer](LightTransport.ReferenceContext.CreateBuffer.md) | Create a new buffer for a number of elements with a given stride. |
| [CreateEvent](LightTransport.ReferenceContext.CreateEvent.md) | Creates a new event. |
| [DestroyBuffer](LightTransport.ReferenceContext.DestroyBuffer.md) | Destroy the buffer with the given ID. |
| [DestroyEvent](LightTransport.ReferenceContext.DestroyEvent.md) | Destroy the event with the given ID. You should call this to free temporary resources associated with an event. Attempting to use the event after it has been destroyed, for example using IDeviceContext.Wait or IDeviceContext.IsCompleted will result in undefined behavior. |
| [Dispose](LightTransport.ReferenceContext.Dispose.md) | Dispose. |
| [Flush](LightTransport.ReferenceContext.Flush.md) | Flush the device context. |
| [GetNativeArray](LightTransport.ReferenceContext.GetNativeArray.md) | Get the NativeArray used for storing buffers in the context. |
| [Initialize](LightTransport.ReferenceContext.Initialize.md) | Initialize the device context. |
| [IsCompleted](LightTransport.ReferenceContext.IsCompleted.md) | Returns true if the asynchronous operation completed. |
| [ReadBuffer](LightTransport.ReferenceContext.ReadBuffer.md) | Read contents of a buffer from the context. |
| [Wait](LightTransport.ReferenceContext.Wait.md) | Wait for an asynchronous event. |
| [WriteBuffer](LightTransport.ReferenceContext.WriteBuffer.md) | Write data into the memory buffer allocated by the context. |
