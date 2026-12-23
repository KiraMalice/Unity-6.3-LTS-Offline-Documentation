---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleRequest-allAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleRequest-allAssets.html"
source_sha256: 2a9b98da49b879e3ebe1e5a93b6a6a7de48d20f6f612b3a8fa31bcd6b8b713a3
---

# [AssetBundleRequest](AssetBundleRequest.md).allAssets

## Declaration

```csharp
public Object[] allAssets;
```

### Description

Asset objects with sub assets being loaded. (Read Only)

Note that accessing asset before [AsyncOperation.isDone](AsyncOperation-isDone.md) is true will stall the loading process.
