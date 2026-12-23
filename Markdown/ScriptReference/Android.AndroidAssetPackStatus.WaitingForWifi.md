---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPackStatus.WaitingForWifi.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPackStatus.WaitingForWifi.html"
source_sha256: eee1418613c6e846682568face2b92c296f23fc9849a77a8665f7878cfbe767c
---

# [AndroidAssetPackStatus](Android.AndroidAssetPackStatus.md).WaitingForWifi

## Declaration

```csharp

```

### Description

Indicates that the device has paused the Android asset pack download until it connects to the WiFi network.

You can call AndroidAssetPacks.RequestToUseMobileDataAsync to ask for the permission to continue download using the mobile data. If such permission is given by the user, the download should resume automatically.
Additional resources: [AndroidAssetPacks.RequestToUseMobileDataAsync](Android.AndroidAssetPacks.RequestToUseMobileDataAsync.md), [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md), [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md).
