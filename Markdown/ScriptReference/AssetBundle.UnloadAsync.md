---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.UnloadAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.UnloadAsync.html"
source_sha256: 55a953902a18c352de5b91ad37a26cea1a6c70cfa0e5b2f2cacb9773d53b1ce3
---

# [AssetBundle](AssetBundle.md).UnloadAsync

## Declaration

```csharp
public AssetBundleUnloadOperation UnloadAsync(bool unloadAllLoadedObjects);
```

### Returns

**AssetBundleUnloadOperation**
Asynchronous unload request for an AssetBundle.

### Description

Unloads assets in the bundle.

When `unloadAllLoadedObjects` is false, tracking data structures and any memory buffers holding content of the AssetBundle will be freed. But any instances of objects loaded from this bundle will remain intact.  
  
When `unloadAllLoadedObjects` is true, all objects that were loaded from this bundle will be destroyed as well. If there are GameObjects in your Scene referencing those assets, the references to them will become missing.  
  
After calling UnloadAsync on an AssetBundle, you cannot load any more objects from that bundle and other operations on the bundle will throw InvalidOperationException.  
  
**Warning:** Unloading an asset bundle that serves as a dependency for other asset bundles still in use can lead to undefined behavior. This includes serialization errors that may occur even if the dependency asset bundle is later reloaded. To avoid such issues, ensure that an asset bundle and all asset bundles that depend on it are unloaded together.  
  
Additional resources: [UnloadAllAssetBundles](AssetBundle.UnloadAllAssetBundles.md), [Unload](AssetBundle.Unload.md), [Using AssetBundles Natively](../Manual/AssetBundles-Native.md).
