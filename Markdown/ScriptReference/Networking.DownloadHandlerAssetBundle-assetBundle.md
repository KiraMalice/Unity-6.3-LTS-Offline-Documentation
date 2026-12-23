---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAssetBundle-assetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAssetBundle-assetBundle.html"
source_sha256: d1cf4b986f02750aaa376d45257c450f4f38c7850e76c49b4c4fb3613a468651
---

# [DownloadHandlerAssetBundle](Networking.DownloadHandlerAssetBundle.md).assetBundle

## Declaration

```csharp
public AssetBundle assetBundle;
```

### Description

Returns the downloaded [AssetBundle](AssetBundle.md), or `null`. (Read Only)

This property returns the asset bundle which has been downloaded (or is downloading, in the case of streamed asset bundles).  
  
If there is an error decoding the asset bundle’s assets, the system will log the error and this property will return `null`.
