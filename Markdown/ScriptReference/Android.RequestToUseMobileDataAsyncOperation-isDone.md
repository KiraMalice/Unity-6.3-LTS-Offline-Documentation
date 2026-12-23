---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.RequestToUseMobileDataAsyncOperation-isDone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.RequestToUseMobileDataAsyncOperation-isDone.html"
source_sha256: 597edb7b66db7e2c138558934d54bc6b33ce5ce3341ad4ffd04762df73249a8e
---

# [RequestToUseMobileDataAsyncOperation](Android.RequestToUseMobileDataAsyncOperation.md).isDone

## Declaration

```csharp
public bool isDone;
```

### Description

Checks if the operation is finished.

Returns `true` if the operation is finished. Otherwise, returns `false`.
After this property returns `true`, you can check [RequestToUseMobileDataAsyncOperation.result](Android.RequestToUseMobileDataAsyncOperation-result.md) to see if the end user allowed the application to use mobile data.
Read-only.
Additional resources: [RequestToUseMobileDataAsyncOperation.keepWaiting](Android.RequestToUseMobileDataAsyncOperation-keepWaiting.md), [RequestToUseMobileDataAsyncOperation.result](Android.RequestToUseMobileDataAsyncOperation-result.md).
