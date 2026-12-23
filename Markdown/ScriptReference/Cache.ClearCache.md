---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cache.ClearCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cache.ClearCache.html"
source_sha256: dd7979d42eac81c9c440402b156a1bad5e79d46135ca1de09fb5a96e280eca4c
---

# [Cache](Cache.md).ClearCache

## Declaration

```csharp
public bool ClearCache();
```

## Declaration

```csharp
public bool ClearCache(int expiration);
```

### Parameters

| Parameter | Description |
| --- | --- |
| expiration | The number of seconds that AssetBundles may remain unused in the cache. |

### Returns

**bool**
Returns True when cache clearing succeeded.

### Description

Removes all cached content in the cache that has been cached by the current application.

Returns false if any cached bundle is in use.
