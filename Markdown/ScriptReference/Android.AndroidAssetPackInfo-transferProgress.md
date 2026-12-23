---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPackInfo-transferProgress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPackInfo-transferProgress.html"
source_sha256: fdcc2b6143f816fbddf0c7e5291ad21e99a7b26c434ee1a1a96a4776d80ff91e
---

# [AndroidAssetPackInfo](Android.AndroidAssetPackInfo.md).transferProgress

## Declaration

```csharp
public float transferProgress;
```

### Description

The transfering progress of the downloaded Android asset pack.

A floating point value. The range is 0 through 1.
Read-only.
Asset packs get compressed to reduce the download size. After they are downloaded, they have to be uncompressed.
Additional resources: [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md).
