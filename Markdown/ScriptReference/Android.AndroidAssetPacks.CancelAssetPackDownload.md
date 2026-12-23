---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPacks.CancelAssetPackDownload.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPacks.CancelAssetPackDownload.html"
source_sha256: e0142025f76ec08795c55ffbc2dc62ac48f8af41006cae5c3d3c40b5b05e5902
---

# [AndroidAssetPacks](Android.AndroidAssetPacks.md).CancelAssetPackDownload

## Declaration

```csharp
public static void CancelAssetPackDownload(string[] assetPackNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPackNames | The array of names of the Android asset packs to cancel the download for. |

### Description

Cancels Android asset pack downloads.

This method directly wraps Google's [PlayCore plug-in](https://developer.android.com/guide/playcore) API. If the PlayCore plug-in is missing, calling this method throws an `InvalidOperationException`.  
  
Additional resources: [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md).
