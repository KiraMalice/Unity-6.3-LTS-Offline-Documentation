---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPacks.RequestToUseMobileDataAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPacks.RequestToUseMobileDataAsync.html"
source_sha256: 77fa13b8d2af1bad8cb7ad2d70b268b67667ebc1aea770d56422564345fc8789
---

# [AndroidAssetPacks](Android.AndroidAssetPacks.md).RequestToUseMobileDataAsync

## Declaration

```csharp
public static Android.RequestToUseMobileDataAsyncOperation RequestToUseMobileDataAsync();
```

### Returns

**RequestToUseMobileDataAsyncOperation**
Returns an object that represents the request operation. If you yield this object inside a coroutine, the coroutine pauses until the operation is complete.

### Description

Requests to use mobile data to download Android asset packs.

If the device is not connected to WiFi, it pauses large Android asset pack downloads until a WiFi connection is available. If this is the case, the asset pack has the AndroidAssetPackStatus.WaitingForWifi status. In this situation, you can call RequestToUseMobileDataAsync to give the end user the option to download your application's asset packs using mobile data.
This method directly wraps Google's PlayCore plugin API. If the PlayCore plugin is missing, calling this method throws an InvalidOperationException exception.
Additional resources: [RequestToUseMobileDataAsyncOperation](Android.RequestToUseMobileDataAsyncOperation.md), [AndroidAssetPacks.CancelAssetPackDownload](Android.AndroidAssetPacks.CancelAssetPackDownload.md), [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md), [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md).

---

## Declaration

```csharp
public static void RequestToUseMobileDataAsync(Action<AndroidAssetPackUseMobileDataRequestResult> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback method to get the result. The callback method must have an AndroidAssetPackUseMobileDataRequestResult parameter. This contains the value that indicates the end user's choice. The application raises this callback a single time after the end user submits their decision. |

### Description

Requests to use mobile data to download Android asset packs.

If the device is not connected to WiFi, it pauses large Android asset pack downloads until a WiFi connection is available. If this is the case, the asset pack has the AndroidAssetPackStatus.WaitingForWifi status. In this situation, you can call RequestToUseMobileDataAsync to give the end user the option to download your application's asset packs using mobile data.
This method directly wraps Google's PlayCore plugin API. If the PlayCore plugin is missing, calling this method throws an InvalidOperationException exception.
Additional resources: [AndroidAssetPackUseMobileDataRequestResult](Android.AndroidAssetPackUseMobileDataRequestResult.md), [AndroidAssetPacks.CancelAssetPackDownload](Android.AndroidAssetPacks.CancelAssetPackDownload.md), [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md), [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md).
