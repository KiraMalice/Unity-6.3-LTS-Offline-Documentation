---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer.SetCounterValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer.SetCounterValue.html"
source_sha256: f8a9172955c666b70643e3ed828895f6dfbf86f16a9d455937b5203e57e4c50c
---

# [ComputeBuffer](ComputeBuffer.md).SetCounterValue

## Declaration

```csharp
public void SetCounterValue(uint counterValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| counterValue | Value of the append/consume counter. |

### Description

Sets counter value of append/consume buffer.

Append/consume and counter buffers (see [ComputeBufferType.Append](ComputeBufferType.Append.md), [ComputeBufferType.Counter](ComputeBufferType.Counter.md)) keep track of the number of elements in them with a special counter variable.
SetCounterValue explicitly sets the counter value.  
  
This can be used to reset the counter or to set it to a specific value.  
  
Note: SetCounterValue can not be called while the buffer is bound via [Graphics.SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md).  
  
Additional resources: [CopyCount](ComputeBuffer.CopyCount.md), [Graphics.SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md).
