---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPackInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPackInfo.html"
source_sha256: b9323f40df0c0497d1b0151acb61ab227c2185f89a34559026622f7ea64894f7
---

# AndroidAssetPackInfo

class in
UnityEngine.Android

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

Represents the download progress of a single Android asset pack.

The download progress is received as a callback after AndroidAssetPacks.DownloadAssetPackAsync is called.
Additional resources: [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [bytesDownloaded](Android.AndroidAssetPackInfo-bytesDownloaded.md) | The downloaded size of the Android asset pack in bytes. |
| [error](Android.AndroidAssetPackInfo-error.md) | Indicates an error which the device encountered when downloading the Android asset pack. |
| [name](Android.AndroidAssetPackInfo-name.md) | The name of the Android asset pack that the device is downloading. |
| [size](Android.AndroidAssetPackInfo-size.md) | The total size of the Android asset pack in bytes. |
| [status](Android.AndroidAssetPackInfo-status.md) | The status of the Android asset pack that the device is downloading. |
| [transferProgress](Android.AndroidAssetPackInfo-transferProgress.md) | The transfering progress of the downloaded Android asset pack. |
