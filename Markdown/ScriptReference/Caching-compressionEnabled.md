---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching-compressionEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching-compressionEnabled.html"
source_sha256: 6f0d36cf9ddbf41a4011c7137364f51423163249e376a1a6ce47cc01c7be8082
---

# [Caching](Caching.md).compressionEnabled

## Declaration

```csharp
public static bool compressionEnabled;
```

### Description

Controls compression of cache data. Enabled by default.

If cache compression is enabled, then all data will be stored in a compressed form using fast LZ4 algorithm.
This property affects only further downloads. It doesn't compress or decompress existing content in the cache.  
  
Default value is "true".  
  
Additional resources: [UnityWebRequestAssetBundle.GetAssetBundle](Networking.UnityWebRequestAssetBundle.GetAssetBundle.md).
