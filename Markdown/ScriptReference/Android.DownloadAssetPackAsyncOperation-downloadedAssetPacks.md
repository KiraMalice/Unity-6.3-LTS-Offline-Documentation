---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.DownloadAssetPackAsyncOperation-downloadedAssetPacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.DownloadAssetPackAsyncOperation-downloadedAssetPacks.html"
source_sha256: 512ad73bafc2a5a3d1aee74008f381e78da99c5ff9fc30afe5ea72aef9add51f
---

# [DownloadAssetPackAsyncOperation](Android.DownloadAssetPackAsyncOperation.md).downloadedAssetPacks

## Declaration

```csharp
public string[] downloadedAssetPacks;
```

### Description

Gets the names of Android asset packs downloaded by this operation.

This property returns the names of asset packs that the device downloaded and made available to the app based on the download request that this async operation represents. To get the path to the directory that contains the assets, call [AndroidAssetPacks.GetAssetPackPath](Android.AndroidAssetPacks.GetAssetPackPath.md).
Read-only.
Additional resources: [AndroidAssetPacks.GetAssetPackPath](Android.AndroidAssetPacks.GetAssetPackPath.md), DownloadAssetPackAsyncOperation.isDone [[DownloadAssetPackAsyncOperation.progress.
