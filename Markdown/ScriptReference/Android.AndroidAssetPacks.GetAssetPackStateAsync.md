---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPacks.GetAssetPackStateAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPacks.GetAssetPackStateAsync.html"
source_sha256: 040dc418c616a9f1b0ac651d669c86c76d9fef06a1171156289ced5ccb9c5cba
---

# [AndroidAssetPacks](Android.AndroidAssetPacks.md).GetAssetPackStateAsync

## Declaration

```csharp
public static Android.GetAssetPackStateAsyncOperation GetAssetPackStateAsync(string[] assetPackNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPackNames | The array of names of the Android asset packs to query the state of. |

### Returns

**GetAssetPackStateAsyncOperation**
An object that represents the query operation. If you yield this object inside a coroutine, the coroutine pauses until the operation is complete.

### Description

Queries the state of Android asset packs.

This method directly wraps Google's [PlayCore plug-in](https://developer.android.com/guide/playcore) API. If the PlayCore plug-in is missing, calling this method throws an `InvalidOperationException`.  
  
Additional resources: [GetAssetPackStateAsyncOperation](Android.GetAssetPackStateAsyncOperation.md), [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md), [AndroidAssetPacks.GetAssetPackPath](Android.AndroidAssetPacks.GetAssetPackPath.md).

---

## Declaration

```csharp
public static void GetAssetPackStateAsync(string[] assetPackNames,
Action<ulong,AndroidAssetPackState[]> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPackNames | The array of names of the Android asset packs to query the state of. |
| callback | The callback method to get the result. Unity raises this callback once when the query is complete and the callback receives the state of queried Android asset packs. The callback method must have two parameters:  - A ulong type parameter which indicates the total size of the queried asset packs. - An array of AndroidAssetPackState which contains the state of each queried asset pack. |

### Description

Queries the state of Android asset packs.

This method directly wraps Google's [PlayCore plug-in](https://developer.android.com/guide/playcore) API. If the PlayCore plug-in is missing, calling this method throws an `InvalidOperationException`.  
  
Additional resources: [AndroidAssetPackState](Android.AndroidAssetPackState.md), [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md), [AndroidAssetPacks.GetAssetPackPath](Android.AndroidAssetPacks.GetAssetPackPath.md).
