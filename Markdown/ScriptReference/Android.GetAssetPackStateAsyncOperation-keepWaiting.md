---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.GetAssetPackStateAsyncOperation-keepWaiting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.GetAssetPackStateAsyncOperation-keepWaiting.html"
source_sha256: 350cd903ca2f5759fcbe8e05f7bc85f993b17d19b200f7467dc47e5c6f0a072a
---

# [GetAssetPackStateAsyncOperation](Android.GetAssetPackStateAsyncOperation.md).keepWaiting

## Declaration

```csharp
public bool keepWaiting;
```

### Description

Checks if the operation is still running.

Returns `true` if the operation is still running. Otherwise, returns `false`.
Once the property returns false, [GetAssetPackStateAsyncOperation.size](Android.GetAssetPackStateAsyncOperation-size.md) and [GetAssetPackStateAsyncOperation.states](Android.GetAssetPackStateAsyncOperation-states.md) properties can be called to get results.
Read-only.
Additional resources: [GetAssetPackStateAsyncOperation.isDone](Android.GetAssetPackStateAsyncOperation-isDone.md), [GetAssetPackStateAsyncOperation.size](Android.GetAssetPackStateAsyncOperation-size.md), [GetAssetPackStateAsyncOperation.states](Android.GetAssetPackStateAsyncOperation-states.md).
