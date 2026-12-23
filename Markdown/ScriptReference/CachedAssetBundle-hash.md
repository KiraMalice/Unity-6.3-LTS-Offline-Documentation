---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CachedAssetBundle-hash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CachedAssetBundle-hash.html"
source_sha256: 8de6384dc73953f5b8b912e88274b96a0937580743fd05f913073abe9a9bca42
---

# [CachedAssetBundle](CachedAssetBundle.md).hash

## Declaration

```csharp
public Hash128 hash;
```

### Description

Hash128 which is used as the version of the AssetBundle.

The file will only be loaded from the cache if it has previously been downloaded with the same hash.
