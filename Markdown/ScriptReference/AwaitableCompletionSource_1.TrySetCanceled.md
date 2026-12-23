---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AwaitableCompletionSource_1.TrySetCanceled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AwaitableCompletionSource_1.TrySetCanceled.html"
source_sha256: 7ac03d52743c425c4bee17f7acb6e2eb99764dc88267c46a3e136fff054eb504
---

# [AwaitableCompletionSource<T0>](AwaitableCompletionSource_1.md).TrySetCanceled

## Declaration

```csharp
public bool TrySetCanceled();
```

### Returns

**bool**
Indicates if the cancellation was successfuly raised.

### Description

Raise cancellation (returns false if the awaitable was already completed or canceled).
