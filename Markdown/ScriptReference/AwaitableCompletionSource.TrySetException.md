---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AwaitableCompletionSource.TrySetException.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AwaitableCompletionSource.TrySetException.html"
source_sha256: 776b3ef1dd9c8b47f65f74f61a7efc4f4987a19992cd9e2e19efb7e7cdd7db9f
---

# [AwaitableCompletionSource](AwaitableCompletionSource.md).TrySetException

## Declaration

```csharp
public bool TrySetException(Exception exception);
```

### Parameters

| Parameter | Description |
| --- | --- |
| exception | Exception to raise in the continuation. |

### Returns

**bool**
Indicates if the completion was successfully raised.

### Description

Raise completion with an exception.
