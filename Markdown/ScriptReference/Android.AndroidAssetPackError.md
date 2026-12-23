---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPackError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPackError.html"
source_sha256: a02cdf3f7b84626df872ebbd06c00a910e179fdc5ea896915ff5e610be93993f
---

# AndroidAssetPackError

enumeration

## Declaration

```csharp

```

### Description

Values that indicate the type of Android asset pack error when the status is either AndroidAssetPackStatus.Failed or AndroidAssetPackStatus.Unknown.

Unity always returns the error value and the status together in AndroidAssetPackInfo or AndroidAssetPackState objects. Unity returns these objects via callback methods after you call either AndroidAssetPacks.DownloadAssetPackAsync or AndroidAssetPacks.GetAssetPackStateAsync. When the status value is AndroidAssetPackStatus.Failed or AndroidAssetPackStatus.Unknown, the error value indicates the cause of the failure. For any other status value, the error value should always be AndroidAssetPackError.NoError.
This enum directly wraps the [AssetPackErrorCode](https://developer.android.com/reference/com/google/android/play/core/assetpacks/model/AssetPackErrorCode) values in the PlayCore API.
Additional resources: [AndroidAssetPackInfo](Android.AndroidAssetPackInfo.md), [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md), [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md), [AndroidAssetPackState](Android.AndroidAssetPackState.md).

### Properties

| Property | Description |
| --- | --- |
| [NoError](Android.AndroidAssetPackError.NoError.md) | Indicates that there is no error. |
| [AppUnavailable](Android.AndroidAssetPackError.AppUnavailable.md) | Indicates that this application is unavailable in the Google's Play Store. |
| [PackUnavailable](Android.AndroidAssetPackError.PackUnavailable.md) | Indicates that the requested Android asset pack is not available in the Google Play Store. |
| [InvalidRequest](Android.AndroidAssetPackError.InvalidRequest.md) | Indicates that the request was invalid. |
| [DownloadNotFound](Android.AndroidAssetPackError.DownloadNotFound.md) | Indicates that the requested download is not found. |
| [ApiNotAvailable](Android.AndroidAssetPackError.ApiNotAvailable.md) | Indicates that the Asset Delivery API is not available. |
| [NetworkError](Android.AndroidAssetPackError.NetworkError.md) | Indicates that the Android asset pack is not accessible because there was an error related to the network connection. |
| [AccessDenied](Android.AndroidAssetPackError.AccessDenied.md) | Indicates that the application does not have permission to download asset packs under the current device circumstances. |
| [InsufficientStorage](Android.AndroidAssetPackError.InsufficientStorage.md) | Indicates that there is not enough storage space on the device to download the Android asset pack. |
| [PlayStoreNotFound](Android.AndroidAssetPackError.PlayStoreNotFound.md) | Indicates that the device does not have the Play Store application installed or has an unofficial version. |
| [NetworkUnrestricted](Android.AndroidAssetPackError.NetworkUnrestricted.md) | Indicates that the app requested to use mobile data while there were no Android asset packs waiting for WiFi. |
| [AppNotOwned](Android.AndroidAssetPackError.AppNotOwned.md) | Indicates that the end user does not own the application on the device. |
| [InternalError](Android.AndroidAssetPackError.InternalError.md) | Indicates that unknown error occured while downloading an asset pack. |
