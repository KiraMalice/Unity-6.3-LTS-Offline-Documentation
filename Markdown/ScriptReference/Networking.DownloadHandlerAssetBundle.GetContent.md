---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAssetBundle.GetContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAssetBundle.GetContent.html"
source_sha256: 05ef7890d2a088139dc2469a44bac6e3354ec72f4ec5343efcc435663f6e1a9a
---

# [DownloadHandlerAssetBundle](Networking.DownloadHandlerAssetBundle.md).GetContent

## Declaration

```csharp
public static AssetBundle GetContent(Networking.UnityWebRequest www);
```

### Parameters

| Parameter | Description |
| --- | --- |
| www | A finished UnityWebRequest object with [DownloadHandlerAssetBundle](Networking.DownloadHandlerAssetBundle.md) attached. |

### Returns

**AssetBundle**
The same as [DownloadHandlerAssetBundle.assetBundle](Networking.DownloadHandlerAssetBundle-assetBundle.md)

### Description

Returns the downloaded [AssetBundle](AssetBundle.md), or `null`.

A static function provided for convenience; equivalent to ((DownloadHandlerAssetBundle)www.downloadHandler).assetBundle.
