---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPacks.GetCoreUnityAssetPackNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPacks.GetCoreUnityAssetPackNames.html"
source_sha256: d4bf7c9ee8198d22e0084e287b383bad28488fa5f6eebf26a07ab6736689d802
---

# [AndroidAssetPacks](Android.AndroidAssetPacks.md).GetCoreUnityAssetPackNames

## Declaration

```csharp
public static string[] GetCoreUnityAssetPackNames();
```

### Returns

**string[]**
An array of asset pack names for core Unity asset packs with the fast-follow or on-demand delivery type. An empty array if Unity didn't create any core asset packs with these delivery types, or if the [PlayCore plug-in](https://developer.android.com/guide/playcore) is missing.

### Description

Gets the names of the core Unity asset packs built for this application that use the fast-follow or on-demand delivery type.

Core Unity asset packs are asset packs that Unity creates automatically when it builds the Android app bundle. Unity creates core asset packs only when you enable **Split Application Binary** in Android Player settings.  
  
This method uses PlayCore APIs, therefore it can only return names of asset packs that use the fast-follow or on-demand delivery types. If this method returns an empty array, to differentiate between the two potential causes, check the [AndroidAssetPacks.coreUnityAssetPacksDownloaded](Android.AndroidAssetPacks-coreUnityAssetPacksDownloaded.md) property.  
  
You can pass the asset pack names that this method returns to other methods such as [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md) or [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md) to get status information or to start the download. However, calling [AndroidAssetPacks.RemoveAssetPack](Android.AndroidAssetPacks.RemoveAssetPack.md) with the names returned by this method has no effect.
