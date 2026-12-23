---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleRequest-asset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleRequest-asset.html"
source_sha256: ad6883894cc2f4720666fd8adc03a69dec09bf19559e1b4a50f567b1f4228f16
---

# [AssetBundleRequest](AssetBundleRequest.md).asset

## Declaration

```csharp
public Object asset;
```

### Description

Asset object being loaded (Read Only).

Note that accessing asset before [AsyncOperation.isDone](AsyncOperation-isDone.md) is true will stall the loading process.
