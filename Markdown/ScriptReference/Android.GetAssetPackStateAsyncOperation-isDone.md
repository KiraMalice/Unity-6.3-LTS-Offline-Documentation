---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.GetAssetPackStateAsyncOperation-isDone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.GetAssetPackStateAsyncOperation-isDone.html"
source_sha256: 2ed3c7dba3db1118c222ba004ef8878339f838f27f82e909e68ecfb26658804a
---

# [GetAssetPackStateAsyncOperation](Android.GetAssetPackStateAsyncOperation.md).isDone

## Declaration

```csharp
public bool isDone;
```

### Description

Checks if the operation is finished.

Returns `true` if the operation is finished. Otherwise, returns `false`.
Once the property returns true, [GetAssetPackStateAsyncOperation.size](Android.GetAssetPackStateAsyncOperation-size.md) and [GetAssetPackStateAsyncOperation.states](Android.GetAssetPackStateAsyncOperation-states.md) properties can be called to get results.
Read-only.
Additional resources: [GetAssetPackStateAsyncOperation.keepWaiting](Android.GetAssetPackStateAsyncOperation-keepWaiting.md), [GetAssetPackStateAsyncOperation.size](Android.GetAssetPackStateAsyncOperation-size.md), [GetAssetPackStateAsyncOperation.states](Android.GetAssetPackStateAsyncOperation-states.md).
