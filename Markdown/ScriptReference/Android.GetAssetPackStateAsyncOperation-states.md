---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.GetAssetPackStateAsyncOperation-states.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.GetAssetPackStateAsyncOperation-states.html"
source_sha256: 5c05130be7dde7b9200c5521bfe3f61de9fc6c7c712d8a17cd5c8aabc2302ca3
---

# [GetAssetPackStateAsyncOperation](Android.GetAssetPackStateAsyncOperation.md).states

## Declaration

```csharp
public AndroidAssetPackState[] states;
```

### Description

Gets the states of all Android asset packs that had their status checked by this operation.

Until the operation is complete and [GetAssetPackStateAsyncOperation.isDone](Android.GetAssetPackStateAsyncOperation-isDone.md) returns true, this returns null.
Read-only.
Additional resources: [AndroidAssetPackState](Android.AndroidAssetPackState.md), [GetAssetPackStateAsyncOperation.isDone](Android.GetAssetPackStateAsyncOperation-isDone.md), [GetAssetPackStateAsyncOperation.size](Android.GetAssetPackStateAsyncOperation-size.md).
