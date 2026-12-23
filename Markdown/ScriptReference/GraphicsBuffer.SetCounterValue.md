---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.SetCounterValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.SetCounterValue.html"
source_sha256: 6d31e61a0d9f749fd4e32774b5b158a9c9215ecdc61cea6a6e92ed916c526b24
---

# [GraphicsBuffer](GraphicsBuffer.md).SetCounterValue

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

Append/consume and counter buffers (see [GraphicsBuffer.Target.Append](GraphicsBuffer.Target.Append.md), [GraphicsBuffer.Target.Counter](GraphicsBuffer.Target.Counter.md)) keep track of the number of elements in them with a special counter variable.
SetCounterValue explicitly sets the counter value.  
  
This can be used to reset the counter or to set it to a specific value.  
  
Note: SetCounterValue can not be called while the buffer is bound via [Graphics.SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md).  
  
Additional resources: [CopyCount](GraphicsBuffer.CopyCount.md), [Graphics.SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md).
