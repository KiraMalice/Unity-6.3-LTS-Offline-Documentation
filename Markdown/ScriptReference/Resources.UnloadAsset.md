---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.UnloadAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.UnloadAsset.html"
source_sha256: 6264a377b55c2a2adf14fc7a2da3c7fcab00a330a127829e3046d09c05e95f02
---

# [Resources](Resources.md).UnloadAsset

## Declaration

```csharp
public static void UnloadAsset(Object assetToUnload);
```

### Description

Unloads `assetToUnload` from memory.

This function can only be called on Assets that are stored on disk.  
  
The referenced asset (assetToUnload) will be unloaded from memory. The object will become invalid and can't be loaded back from disk. Any subsequently loaded Scenes or assets that reference the asset on disk will cause a new instance of the object to be loaded from disk. This new instance will not be connected to the previously unloaded object.
