---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IDeviceContext.CreateEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IDeviceContext.CreateEvent.html"
source_sha256: 4a3cabe3bfba665f30d50e8f339200fb677acf5021927b67d17b0540ac9e594e
---

# [IDeviceContext](LightTransport.IDeviceContext.md).CreateEvent

## Declaration

```csharp
public LightTransport.EventID CreateEvent();
```

### Returns

**EventID**
Unique identifier for the newly created event.

### Description

Creates a synchronization event for tracking asynchronous operations.

Events provide a mechanism to track the completion status of asynchronous operations such as ReadBuffer and WriteBuffer. Each event can be used only once. After being passed to a read or write operation, it cannot be reused.  
  
Use Wait to block until an event completes, or IsCompleted to check completion status without blocking.  
  
**Important:** Events are single-use and must be destroyed with DestroyEvent after use to prevent resource leaks.

```csharp
// Create an event to track a write operation
var writeEvent = context.CreateEvent();
context.WriteBuffer(bufferSlice, inputData, writeEvent);

// Check if the operation completed
if (context.IsCompleted(writeEvent))
{
    Console.WriteLine("Write operation completed");
    context.DestroyEvent(writeEvent);
}
```
