---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.RequestToUseMobileDataAsyncOperation-keepWaiting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.RequestToUseMobileDataAsyncOperation-keepWaiting.html"
source_sha256: 00488f84e6b128a2f1b10ee9eab89df11baa66ec822711270ae36e005f9596c6
---

# [RequestToUseMobileDataAsyncOperation](Android.RequestToUseMobileDataAsyncOperation.md).keepWaiting

## Declaration

```csharp
public bool keepWaiting;
```

### Description

Checks if the operation is still running.

Returns `true` if the operation is still running. Otherwise, returns `false`.
After this property returns `false`, you can check [RequestToUseMobileDataAsyncOperation.result](Android.RequestToUseMobileDataAsyncOperation-result.md) to see if the end user allowed the application to use mobile data.
Read-only.
Additional resources: [RequestToUseMobileDataAsyncOperation.isDone](Android.RequestToUseMobileDataAsyncOperation-isDone.md), [RequestToUseMobileDataAsyncOperation.result](Android.RequestToUseMobileDataAsyncOperation-result.md).
