---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.StopAssetEditing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.StopAssetEditing.html"
source_sha256: d43172a8498862a8c32e35b3761f7a429cab5fdc62e7d10dc54b93df577a277a
---

# [AssetDatabase](AssetDatabase.md).StopAssetEditing

## Declaration

```csharp
public static void StopAssetEditing();
```

### Description

Ends the Asset Database's temporary paused state, allowing it to resume normal automatic imports.

This method is designed to be called after [AssetDatabase.StartAssetEditing](AssetDatabase.StartAssetEditing.md), to end the asset editing phase and complete the import of the new or modified assets.  
  
See [AssetDatabase.StartAssetEditing](AssetDatabase.StartAssetEditing.md) for more information.
