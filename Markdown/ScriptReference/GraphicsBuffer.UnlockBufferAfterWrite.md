---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.UnlockBufferAfterWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.UnlockBufferAfterWrite.html"
source_sha256: 270079b3c1bd45d23dfa0ac26b55ff472da5c8684539d759d6fd94df0e0b7d41
---

# [GraphicsBuffer](GraphicsBuffer.md).UnlockBufferAfterWrite

## Declaration

```csharp
public void UnlockBufferAfterWrite(int countWritten);
```

### Parameters

| Parameter | Description |
| --- | --- |
| countWritten | Number of elements written to the buffer. Counted from the first element. |

### Description

Ends a write operation to the buffer

This call ends a write operation on the buffer. When you call this method, Unity marks the native array returned by the corresponding [GraphicsBuffer.LockBufferForWrite](GraphicsBuffer.LockBufferForWrite.md) call as unusable, you don't need to call the Dispose method on the array.
