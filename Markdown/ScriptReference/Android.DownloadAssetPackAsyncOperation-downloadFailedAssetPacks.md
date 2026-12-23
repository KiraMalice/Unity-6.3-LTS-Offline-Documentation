---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.DownloadAssetPackAsyncOperation-downloadFailedAssetPacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.DownloadAssetPackAsyncOperation-downloadFailedAssetPacks.html"
source_sha256: 0ec6ec52c805c6d12b8586af4912114bf2fc8e91000074b30914fd9474296f4c
---

# [DownloadAssetPackAsyncOperation](Android.DownloadAssetPackAsyncOperation.md).downloadFailedAssetPacks

## Declaration

```csharp
public string[] downloadFailedAssetPacks;
```

### Description

Gets the names of Android asset packs that failed to download.

The Android asset pack names this property returns correspond to asset pack downloads that either failed due to some error or that the end user canceled. For more information, call [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md) and pass a callback method to it. Unity raises the callback with additional information, such as the error code, during the download.
Note: This list also includes the names of Android asset packs for which Google's PlayCore API did not raise any callbacks. This happens if you access this property right away after calling DownloadAssetPackAsync, before the PlayCore API raises any of the callbacks.
Read-only.
Additional resources: DownloadAssetPackAsyncOperation.isDone [[DownloadAssetPackAsyncOperation.progress.
