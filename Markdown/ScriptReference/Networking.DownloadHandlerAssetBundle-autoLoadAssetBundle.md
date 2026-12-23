---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAssetBundle-autoLoadAssetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAssetBundle-autoLoadAssetBundle.html"
source_sha256: ed593566018f63f7fd99439b8091050fb333808346dde09fceb56c5c3c696745
---

# [DownloadHandlerAssetBundle](Networking.DownloadHandlerAssetBundle.md).autoLoadAssetBundle

## Declaration

```csharp
public bool autoLoadAssetBundle;
```

### Description

If true, the AssetBundle will be loaded as part of the [UnityWebRequest](Networking.UnityWebRequest.md) process. If false, the [AssetBundle](AssetBundle.md) will be loaded on demand when accessing the [DownloadHandlerAssetBundle.assetBundle](Networking.DownloadHandlerAssetBundle-assetBundle.md) property.

Default: false.
