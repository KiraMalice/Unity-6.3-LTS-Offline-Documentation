---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cache-maximumAvailableStorageSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cache-maximumAvailableStorageSpace.html"
source_sha256: d7277b67e468fa08f5bd2284935fb28287fce159fd6705afc1624470ac3bed39
---

# [Cache](Cache.md).maximumAvailableStorageSpace

## Declaration

```csharp
public long maximumAvailableStorageSpace;
```

### Description

Allows you to specify the total number of bytes that can be allocated for the cache.

This value can be set to a smaller number in order to limit the amount of storage space used by cached AssetBundles.
This property does not account for total available storage space. If a user's computer has less available storage space on the drive where the cache is located than maximumAvailableStorageSpace, the full amount of maximumAvailableStorageSpace will not be usable.
Cache storage is allocated on an as-needed basis in order to minimize storage space usage.
