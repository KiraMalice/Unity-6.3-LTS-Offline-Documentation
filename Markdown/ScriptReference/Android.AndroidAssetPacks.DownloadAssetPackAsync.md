---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPacks.DownloadAssetPackAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPacks.DownloadAssetPackAsync.html"
source_sha256: 519c9ce504ec1776e1058cb69a2d76fe9b5fff1755b3254d6fd70b94263bf67b
---

# [AndroidAssetPacks](Android.AndroidAssetPacks.md).DownloadAssetPackAsync

## Declaration

```csharp
public static Android.DownloadAssetPackAsyncOperation DownloadAssetPackAsync(string[] assetPackNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPackNames | The array of names of Android asset packs to download. |

### Returns

**DownloadAssetPackAsyncOperation**
An object that represents the download operation. If you yield this object inside a coroutine, the coroutine pauses until the operation is complete.

### Description

Downloads Android asset packs to the device.

This method directly wraps Google's [PlayCore plug-in](https://developer.android.com/guide/playcore) API. If the PlayCore plug-in is missing, calling this method throws an `InvalidOperationException`.  
  
Additional resources: [DownloadAssetPackAsyncOperation](Android.DownloadAssetPackAsyncOperation.md), [AndroidAssetPackInfo](Android.AndroidAssetPackInfo.md), [AndroidAssetPacks.CancelAssetPackDownload](Android.AndroidAssetPacks.CancelAssetPackDownload.md), [AndroidAssetPacks.GetAssetPackPath](Android.AndroidAssetPacks.GetAssetPackPath.md), [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md), [AndroidAssetPacks.RemoveAssetPack](Android.AndroidAssetPacks.RemoveAssetPack.md), [AndroidAssetPacks.RequestToUseMobileDataAsync](Android.AndroidAssetPacks.RequestToUseMobileDataAsync.md).

---

## Declaration

```csharp
public static void DownloadAssetPackAsync(string[] assetPackNames,
Action<AndroidAssetPackInfo> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPackNames | The array of names of Android asset packs to download. |
| callback | The callback method to inform about download progress. It gets called multiple times for each asset pack during its download. The callback method must have a parameter of AndroidAssetPackInfo type. The default value is null. |

### Description

Downloads Android asset packs.

This method directly wraps Google's [PlayCore plug-in](https://developer.android.com/guide/playcore) API. If the PlayCore plug-in is missing, calling this method throws an `InvalidOperationException`.  
  
Additional resources: [AndroidAssetPackInfo](Android.AndroidAssetPackInfo.md), [AndroidAssetPacks.CancelAssetPackDownload](Android.AndroidAssetPacks.CancelAssetPackDownload.md), [AndroidAssetPacks.GetAssetPackPath](Android.AndroidAssetPacks.GetAssetPackPath.md), [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md), [AndroidAssetPacks.RemoveAssetPack](Android.AndroidAssetPacks.RemoveAssetPack.md), [AndroidAssetPacks.RequestToUseMobileDataAsync](Android.AndroidAssetPacks.RequestToUseMobileDataAsync.md).
