---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.GetAssetPackStateAsyncOperation-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.GetAssetPackStateAsyncOperation-size.html"
source_sha256: 90909f71f578165ca36ee174e9053386d2c502b81a2ef4686503bd5a244141b5
---

# [GetAssetPackStateAsyncOperation](Android.GetAssetPackStateAsyncOperation.md).size

## Declaration

```csharp
public ulong size;
```

### Description

Gets the total size in bytes of all Android asset packs that had their status checked by this operation.

Until the operation is complete and [GetAssetPackStateAsyncOperation.isDone](Android.GetAssetPackStateAsyncOperation-isDone.md) returns true, this returns 0.
This value includes the size of both already downloaded and not yet installed Android asset packs.
Read-only.
Additional resources: [GetAssetPackStateAsyncOperation.isDone](Android.GetAssetPackStateAsyncOperation-isDone.md), [GetAssetPackStateAsyncOperation.states](Android.GetAssetPackStateAsyncOperation-states.md).
