---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.UnloadAllAssetBundles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.UnloadAllAssetBundles.html"
source_sha256: faa2d5262c31341202f3131a27d5d66846e427fd7a1775e082107a2d9e7e45d6
---

# [AssetBundle](AssetBundle.md).UnloadAllAssetBundles

## Declaration

```csharp
public static void UnloadAllAssetBundles(bool unloadAllObjects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| unloadAllObjects | Determines whether the current instances of objects loaded from AssetBundles will also be unloaded. |

### Description

Unloads all currently loaded AssetBundles.

When `unloadAllObjects` is false, tracking data structures and any memory buffers holding content of the AssetBundle will be freed. But any instances of objects loaded from this bundle will remain intact.  
  
When `unloadAllObjects` is true, all objects that were loaded from the currently loaded bundles will be destroyed as well. If there are GameObjects in your Scene referencing those assets, the references to them will become missing.  
  
In either case you won't be able to load any more objects from the currently loaded bundles unless they are reloaded.  
  
**Note:** Passing a value of `false` for `unloadAllObjects` can cause unexpected behavior in the Editor. For example, the [Mip Map Streaming](../Manual/TextureStreaming.md) system might still reference textures loaded from a bundle after exiting play mode. This means when the Mip Map streaming system tries to update each texture's mipmaps, it can't access the unloaded bundle and displays errors in the console. To avoid this, use [conditional compilation](../Manual/platform-dependent-compilation.md) to pass `true` in the Editor, and `false` in builds.
See [AssetBundles compression](../Manual/AssetBundles-Cache.md) for a description of the different compression formats used and their impact on memory while loaded.  
  
Additional resources: [Unload](AssetBundle.Unload.md), [UnloadAsync](AssetBundle.UnloadAsync.md), [Using AssetBundles Natively](../Manual/AssetBundles-Native.md).
