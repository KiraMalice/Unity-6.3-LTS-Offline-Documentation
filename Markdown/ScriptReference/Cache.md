---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cache.html"
source_sha256: 2ffe612f04e576ebeb19b6c360f034a0af08c7cb7a4735486cfca002c6bee85f
---

# Cache

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Data structure for cache. For more information, see [Caching.AddCache](Caching.AddCache.md).

\*\*Note:\*\* The Cache API is not supported in WebGL because AssetBundles are stored in the browser cache for the WebGL platform.

### Properties

| Property | Description |
| --- | --- |
| [expirationDelay](Cache-expirationDelay.md) | The number of seconds that an AssetBundle may remain unused in the cache before it is automatically deleted. |
| [index](Cache-index.md) | Returns the index of the cache in the cache list. |
| [maximumAvailableStorageSpace](Cache-maximumAvailableStorageSpace.md) | Allows you to specify the total number of bytes that can be allocated for the cache. |
| [path](Cache-path.md) | Returns the path of the cache. |
| [readOnly](Cache-readOnly.md) | Returns true if the cache is readonly. |
| [ready](Cache-ready.md) | Returns true if the cache is ready. |
| [spaceFree](Cache-spaceFree.md) | Returns the number of currently unused bytes in the cache. |
| [spaceOccupied](Cache-spaceOccupied.md) | Returns the used disk space in bytes. |
| [valid](Cache-valid.md) | Returns true if the cache is valid. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearCache](Cache.ClearCache.md) | Removes all cached content in the cache that has been cached by the current application. |
