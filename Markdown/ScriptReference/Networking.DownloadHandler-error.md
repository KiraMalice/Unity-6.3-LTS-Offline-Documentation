---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler-error.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler-error.html"
source_sha256: e52a725b92ba84abec46b8ed498c3b60ed014a1074352a23cf91032eed5f2f7d
---

# [DownloadHandler](Networking.DownloadHandler.md).error

## Declaration

```csharp
public string error;
```

### Description

Error message describing a failure that occurred inside the download handler.

When a UnityWebRequest ends with the result, [UnityWebRequest.Result.DataProcessingError](Networking.UnityWebRequest.Result.DataProcessingError.md), this property contains a message describing the error. For example, when an AssetBundle is successfully downloaded, but cannot be loaded, this property explains the reason the asset bundle could not be loaded.
