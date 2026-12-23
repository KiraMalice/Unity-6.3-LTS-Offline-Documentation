---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AwaitableCompletionSource.TrySetCanceled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AwaitableCompletionSource.TrySetCanceled.html"
source_sha256: dda84eb4bff7bfde9f9fe39af482cf6f6706bf3a933419bc9287a9c67517daa5
---

# [AwaitableCompletionSource](AwaitableCompletionSource.md).TrySetCanceled

## Declaration

```csharp
public bool TrySetCanceled();
```

### Returns

**bool**
Indicates if the cancellation was successfuly raised.

### Description

Raise cancellation (returns false if the awaitable was already completed or canceled).
