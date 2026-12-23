---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidAssetPackError.InternalError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidAssetPackError.InternalError.html"
source_sha256: f53e885c5737100146e037b5afcd43eb121c4d705d06af3e802090c36bed07f3
---

# [AndroidAssetPackError](Android.AndroidAssetPackError.md).InternalError

## Declaration

```csharp

```

### Description

Indicates that unknown error occured while downloading an asset pack.

Some possible causes of this are:

- You are trying to use PlayCore API to access install-time delivered Android asset pack.
- You are testing a locally built application (not installed from the Google Play Store) and the Android asset pack with the specified name does not exist.

Additional resources: [AndroidAssetPacks.DownloadAssetPackAsync](Android.AndroidAssetPacks.DownloadAssetPackAsync.md), [AndroidAssetPacks.GetAssetPackStateAsync](Android.AndroidAssetPacks.GetAssetPackStateAsync.md).
