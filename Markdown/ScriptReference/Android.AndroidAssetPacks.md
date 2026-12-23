---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPacks.html"
source_sha256: 30084732270ab28c4e41863046a6ab1a380ac0a94c965ab13d832c7db9e90f29
---

# AndroidAssetPacks

class in
UnityEngine.Android

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

Provides methods for handling Android asset packs.

Methods in this class are either direct wrappers of java APIs in Google's PlayCore plugin, or depend on values that the PlayCore API returns. Therefore to use it, the gradle project must include the "com.google.android.play:core" dependency. If your project contains custom asset packs or you enable **Split Application Binary** in Player Settings, Unity automatically adds this dependency to the unityLibrary submodule's build.gradle file. If the PlayCore plugin is missing, calling any wrapper throws an InvalidOperationException exception.
Note that PlayCore APIs only work with fast-follow and on-demand delivery type asset packs, therefore methods in this class have the same limitation.

### Static Properties

| Property | Description |
| --- | --- |
| [coreUnityAssetPacksDownloaded](Android.AndroidAssetPacks-coreUnityAssetPacksDownloaded.md) | Checks if all core Unity asset packs are downloaded. |

### Static Methods

| Method | Description |
| --- | --- |
| [CancelAssetPackDownload](Android.AndroidAssetPacks.CancelAssetPackDownload.md) | Cancels Android asset pack downloads. |
| [DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md) | Downloads Android asset packs to the device. |
| [GetAssetPackPath](Android.AndroidAssetPacks.GetAssetPackPath.md) | Gets the full path to the location where the device stores the assets for the Android asset pack. |
| [GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md) | Queries the state of Android asset packs. |
| [GetCoreUnityAssetPackNames](Android.AndroidAssetPacks.GetCoreUnityAssetPackNames.md) | Gets the names of the core Unity asset packs built for this application that use the fast-follow or on-demand delivery type. |
| [RemoveAssetPack](Android.AndroidAssetPacks.RemoveAssetPack.md) | Removes the specified Android asset pack from the device. |
| [RequestToUseMobileDataAsync](Android.AndroidAssetPacks.RequestToUseMobileDataAsync.md) | Requests to use mobile data to download Android asset packs. |
