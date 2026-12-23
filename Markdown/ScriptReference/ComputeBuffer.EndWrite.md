---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer.EndWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer.EndWrite.html"
source_sha256: c570227f11f72016b13be1bca00d567dba48d0607432c157c6091e276f545c53
---

# [ComputeBuffer](ComputeBuffer.md).EndWrite

## Declaration

```csharp
public void EndWrite(int countWritten);
```

### Parameters

| Parameter | Description |
| --- | --- |
| countWritten | Number of elements written to the buffer. Counted from the first element. |

### Description

Ends a write operation to the buffer

This call ends a write operation on the buffer. When you call this method, Unity marks the native array returned by the corresponding [ComputeBuffer.BeginWrite](ComputeBuffer.BeginWrite.md) call as unusable, and then disposes of it.
