---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.EventID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.EventID.html"
source_sha256: 950ff953da64f42f0ab86e6d1a15684d41a4e73b0ae7b967ef84e16f1d79cd0f
---

# EventID

struct in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

Unique identifier for tracking asynchronous operations executing on a device context.

The EventID is used to track the completion status of asynchronous operations such as buffer reads and writes. Each EventID represents a unique operation and provides a mechanism to query completion status or wait for operation completion.  
  
Key characteristics of EventID:

- Single-use: Each EventID can only be used for one operation.
- Non-reusable: After being passed to an operation, it cannot be reused.
- Must be destroyed: Use [IDeviceContext.DestroyEvent](LightTransport.IDeviceContext.DestroyEvent.md) to prevent resource leaks.
- Thread-safe: Can be queried from different threads.

EventIDs are commonly used with:

- [IDeviceContext.ReadBuffer](LightTransport.IDeviceContext.ReadBuffer.md) and [IDeviceContext.WriteBuffer](LightTransport.IDeviceContext.WriteBuffer.md) operations.
- [IDeviceContext.Wait](LightTransport.IDeviceContext.Wait.md) for blocking until completion.
- [IDeviceContext.IsCompleted](LightTransport.IDeviceContext.IsCompleted.md) for non-blocking status checks.

```csharp
// Create events to track multiple async operations
var writeEvent = context.CreateEvent();
var readEvent = context.CreateEvent();

// Start async write operation
context.WriteBuffer(bufferSlice, inputData, writeEvent);

// Start async read operation (depends on write completing)
context.ReadBuffer(bufferSlice, outputData, readEvent);

// Submit all operations for execution
context.Flush();

// Wait for write to complete before proceeding
bool writeSuccess = context.Wait(writeEvent);
Assert.IsTrue(writeSuccess);

// Check if read completed without blocking
if (context.IsCompleted(readEvent))
{
    Debug.Log("Read operation completed");
}
else
{
    // Wait for read to complete
    bool readSuccess = context.Wait(readEvent);
    Assert.IsTrue(readSuccess);
}

// Clean up events.
context.DestroyEvent(writeEvent);
context.DestroyEvent(readEvent);
```

### Properties

| Property | Description |
| --- | --- |
| [Value](LightTransport.EventID.Value.md) | The underlying event identifier value. |

### Constructors

| Constructor | Description |
| --- | --- |
| [EventID](LightTransport.EventID-ctor.md) | Construct a new EventID object. |
