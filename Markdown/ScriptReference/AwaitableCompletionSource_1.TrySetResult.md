---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AwaitableCompletionSource_1.TrySetResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AwaitableCompletionSource_1.TrySetResult.html"
source_sha256: 75b20d8951c3a1923a1b4e142b3040b22b2869efdcf1882eb9b3649e2937d3b0
---

# [AwaitableCompletionSource<T0>](AwaitableCompletionSource_1.md).TrySetResult

## Declaration

```csharp
public bool TrySetResult(ref T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Value to pass to the awaitable continuation. |

### Returns

**bool**
Indicates if the completion was successfully raised.

### Description

Raise the awaitable completion.
