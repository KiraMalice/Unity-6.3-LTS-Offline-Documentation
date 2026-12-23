---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleCreateRequest-assetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleCreateRequest-assetBundle.html"
source_sha256: f3b6175fc25f45e2fb8f9c20f180f21765ae775d34a85ed9acec571cf7de4655
---

# [AssetBundleCreateRequest](AssetBundleCreateRequest.md).assetBundle

## Declaration

```csharp
public AssetBundle assetBundle;
```

### Description

Asset object being loaded (Read Only).

Note that accessing asset before [AsyncOperation.isDone](AsyncOperation-isDone.md) is true will stall the loading process.
