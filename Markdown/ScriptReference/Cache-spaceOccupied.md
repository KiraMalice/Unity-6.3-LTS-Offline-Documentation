---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cache-spaceOccupied.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cache-spaceOccupied.html"
source_sha256: 09e96505aedf0f6a9ec14f28c63dc99f328b8d29608161755d9b31b2e83e14df
---

# [Cache](Cache.md).spaceOccupied

## Declaration

```csharp
public long spaceOccupied;
```

### Description

Returns the used disk space in bytes.

Initially this is 0. As you download AssetBundles to the cache, this will increase.
If insufficient space is available in the cache to store a requested AssetBundle, the least-recently-used cached AssetBundles in the cache will be iteratively removed until enough space is available for the new AssetBundle.
