---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPacks.RemoveAssetPack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPacks.RemoveAssetPack.html"
source_sha256: f35791efcc2ca94f40c42eb311902bb87d8c49d8248d9fef88cd4a79cd7efe20
---

# [AndroidAssetPacks](Android.AndroidAssetPacks.md).RemoveAssetPack

## Declaration

```csharp
public static void RemoveAssetPack(string assetPackName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPackName | The name of the Android asset pack to remove. |

### Description

Removes the specified Android asset pack from the device.

This method directly wraps Google's [PlayCore plug-in](https://developer.android.com/guide/playcore) API. If the PlayCore plug-in is missing, calling this method throws an `InvalidOperationException`.  
  
If you call this method with any core Unity asset pack names that [AndroidAssetPacks.GetCoreUnityAssetPackNames](Android.AndroidAssetPacks.GetCoreUnityAssetPackNames.md) returns as a parameter, the method has no effect.  
  
Additional resources: [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md).
