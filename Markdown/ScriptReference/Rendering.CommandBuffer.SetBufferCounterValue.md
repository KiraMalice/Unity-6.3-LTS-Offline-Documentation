---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetBufferCounterValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetBufferCounterValue.html"
source_sha256: f09a2f7766050dcbb71ed6a7053ce04111dd8e702d1fbd1a1884adf6b47b3370
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetBufferCounterValue

## Declaration

```csharp
public void SetBufferCounterValue(ComputeBuffer buffer,
uint counterValue);
```

## Declaration

```csharp
public void SetBufferCounterValue(GraphicsBuffer buffer,
uint counterValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | The destination buffer. |
| counterValue | Value of the append/consume counter. |

### Description

Adds a command to set the counter value of append/consume buffer.

Append/consume and counter buffers (see [ComputeBufferType.Append](ComputeBufferType.Append.md), [ComputeBufferType.Counter](ComputeBufferType.Counter.md)) keep track of the number of elements in them with a special counter variable.
SetCounterValue explicitly sets the counter value.  
  
This can be used to reset the counter or to set it to a specific value.  
  
Note: SetCounterValue can not be called while the buffer is bound via [CommandBuffer.SetRandomWriteTarget](Rendering.CommandBuffer.SetRandomWriteTarget.md).
