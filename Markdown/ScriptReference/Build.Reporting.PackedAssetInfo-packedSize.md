---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.PackedAssetInfo-packedSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.PackedAssetInfo-packedSize.html"
source_sha256: feab704b685ed505fd5766494718fd23945ebc10ae62f09a6560690c484ec7a1
---

# [PackedAssetInfo](Build.Reporting.PackedAssetInfo.md).packedSize

## Declaration

```csharp
public ulong packedSize;
```

### Description

The size in bytes of the Packed Asset.

This is the size prior to any compression. The actual size on disk can be smaller when the file is stored inside a Unity Archive (e.g. in the case of a AssetBundle, or a Player built with [BuildOptions.CompressWithLz4HC](BuildOptions.CompressWithLz4HC.md)).  
  
Note: there can be extra padding bytes inserted between Packed Assets, added for alignment purpose.
Because of this, the offset + packedSize may be slightly smaller than the offset of the next element in the PackedAsset array.  
  
Additional resources: PackedAssets.\_contents
