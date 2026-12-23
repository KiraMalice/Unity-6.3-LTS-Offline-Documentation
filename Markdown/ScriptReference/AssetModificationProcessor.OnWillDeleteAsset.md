---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetModificationProcessor.OnWillDeleteAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetModificationProcessor.OnWillDeleteAsset.html"
source_sha256: 7cbc491c3baad82068b9620bdaafa4687ee1faaf780a085d760fbaeaf33c3ab1
---

# [AssetModificationProcessor](AssetModificationProcessor.md).OnWillDeleteAsset(string,RemoveAssetOptions)

## Declaration

```csharp

```

### Description

This is called by Unity when it is about to delete an asset from disk.

If this is implemented, it allows you to delete the asset yourself.
Deletion of a file can be prevented by returning [AssetDeleteResult.FailedDelete](AssetDeleteResult.FailedDelete.md)
You should not call any Unity AssetDatabase api from within this callback, preferably keep to file operations or VCS apis.
