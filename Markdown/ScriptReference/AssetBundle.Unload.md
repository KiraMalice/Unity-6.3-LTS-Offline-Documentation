---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.Unload.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.Unload.html"
source_sha256: 35a99682d36df85edd8c831e062167d170effa46375e84c8e0dd8d97b6fbb8dc
---

# [AssetBundle](AssetBundle.md).Unload

## Declaration

```csharp
public void Unload(bool unloadAllLoadedObjects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unloadAllLoadedObjects | Determines whether the current instances of objects loaded from the AssetBundle will also be unloaded. |

### Description

Unloads an AssetBundle freeing its data.

When `unloadAllLoadedObjects` is false, tracking data structures and any memory buffers holding content of the AssetBundle are freed, but any instances of objects loaded from the bundle remain intact.  
  
When `unloadAllLoadedObjects` is true, all objects that were loaded from the bundle are destroyed. If any GameObjects in a Scene reference the destroyed assets, these references become missing.  
  
In either case no more objects can be loaded from from the bundle unless it is reloaded.  
  
For example, if a Material `M` is loaded from AssetBundle `AB`:

- `AB.Unload(true)` destroys all instances of `M` referenced in the active scene.
- `AB.Unload(false)` keeps `M` instances in memory but detaches them from `AB`, causing duplicates if `AB` is reloaded.

**Warning:** Unloading an AssetBundle that serves as a dependency for other asset bundles still in use can lead to undefined behavior. This includes serialization errors that may occur even if the dependency AssetBundle is later reloaded. To avoid such issues, ensure that an AssetBundle and all AssetBundles that depend on it are unloaded together.  
  
For more information on the different compression formats used and their impact on memory while loaded, refer to [AssetBundle compression formats](../Manual/assetbundles-compression-format.md) .  
  
Additional resources: [UnloadAllAssetBundles](AssetBundle.UnloadAllAssetBundles.md), [UnloadAsync](AssetBundle.UnloadAsync.md), [Using AssetBundles Natively](../Manual/AssetBundles-Native.md).
