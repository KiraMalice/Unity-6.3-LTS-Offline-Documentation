---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AwaitableCompletionSource_1.TrySetException.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AwaitableCompletionSource_1.TrySetException.html"
source_sha256: 8334eae9eadea8e07646b542eace6a2923efcd248d78cdeca912767a04aec27c
---

# [AwaitableCompletionSource<T0>](AwaitableCompletionSource_1.md).TrySetException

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
