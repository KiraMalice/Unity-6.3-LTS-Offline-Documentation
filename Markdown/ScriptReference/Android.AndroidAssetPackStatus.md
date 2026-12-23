---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPackStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPackStatus.html"
source_sha256: 1787c2f46885dd12f985e05c5a39c8367a79ec1dca9512ff14c36c82411d2443
---

# AndroidAssetPackStatus

enumeration

## Declaration

```csharp

```

### Description

Values that indicate the status of an Android asset pack.

Unity always returns the status value and the error together in AndroidAssetPackInfo or AndroidAssetPackState objects. Unity returns these objects via callback methods after you call either AndroidAssetPacks.DownloadAssetPackAsync or AndroidAssetPacks.GetAssetPackStateAsync.
When the status value is AndroidAssetPackStatus.Failed or AndroidAssetPackStatus.Unknown, the error value indicates the cause of the failure. For any other status value, the error value should always be AndroidAssetPackError.NoError.
This enum directly wraps the [AssetPackStatus](https://developer.android.com/reference/com/google/android/play/core/assetpacks/model/AssetPackStatus) values in the PlayCore API.
Additional resources: [AndroidAssetPackInfo](Android.AndroidAssetPackInfo.md), [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md), [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md), [AndroidAssetPackState](Android.AndroidAssetPackState.md).

### Properties

| Property | Description |
| --- | --- |
| [Unknown](Android.AndroidAssetPackStatus.Unknown.md) | Indicates that the Android asset pack is not available for the application. |
| [Pending](Android.AndroidAssetPackStatus.Pending.md) | Indicates that the Android asset pack status should soon change. |
| [Downloading](Android.AndroidAssetPackStatus.Downloading.md) | Indicates that the device is downloading the Android asset pack. |
| [Transferring](Android.AndroidAssetPackStatus.Transferring.md) | Indicates that the device has downloaded the Android asset pack and is unpacking the asset pack to its final location. |
| [Completed](Android.AndroidAssetPackStatus.Completed.md) | Indicates that the device has downloaded the Android asset pack and the asset pack is available to the application. |
| [Failed](Android.AndroidAssetPackStatus.Failed.md) | Indicates that the device failed to download the Android asset pack. |
| [Canceled](Android.AndroidAssetPackStatus.Canceled.md) | Indicates that the Android asset pack download is canceled. |
| [WaitingForWifi](Android.AndroidAssetPackStatus.WaitingForWifi.md) | Indicates that the device has paused the Android asset pack download until it connects to the WiFi network. |
| [NotInstalled](Android.AndroidAssetPackStatus.NotInstalled.md) | Indicates that the Android asset pack is not installed. |
