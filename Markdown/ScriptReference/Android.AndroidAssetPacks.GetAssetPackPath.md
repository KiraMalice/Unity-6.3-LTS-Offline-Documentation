---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPacks.GetAssetPackPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPacks.GetAssetPackPath.html"
source_sha256: bba0c6e2df7683a6eca957ec92775913216d0a941d2024d71da56d228e857d23
---

# [AndroidAssetPacks](Android.AndroidAssetPacks.md).GetAssetPackPath

## Declaration

```csharp
public static string GetAssetPackPath(string assetPackName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPackName | The name of the Android asset pack to get path. |

### Returns

**string**
The full path to the location where the device stores the assets for the Android asset pack. An empty string if the asset pack you specify is not on the device, or if it doesn't use the fast-follow or on-demand delivery type.

### Description

Gets the full path to the location where the device stores the assets for the Android asset pack.

This method directly wraps Google's [PlayCore plug-in](https://developer.android.com/guide/playcore) API. If the PlayCore plug-in is missing, calling this method throws an `InvalidOperationException`.  
  
You can use the returned path with file I/O methods to access assets inside.  
  
Additional resources: [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md).
