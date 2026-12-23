---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImportContext.SetMainObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImportContext.SetMainObject.html"
source_sha256: d0591fd79a53f78839405f23578ea28dc1137eccfb0d00868fe12bd214ab38be
---

# [AssetImportContext](AssetImporters.AssetImportContext.md).SetMainObject

## Declaration

```csharp
public void SetMainObject(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object to be set as the main object. This object must already be added with the AddObjectToAsset method. |

### Description

Sets the main object for import.

Use this method to specify the main object in the asset file.  
  
 Note:
Before invoking this method, the object that is passed as the argument must first be added with AddObjectToAsset.
If this method is not called, then one of the objects added through AddObjectToAsset is arbitrarily promoted as the main object.
If objects of type [GameObject](GameObject.md) are added through AddObjectToAsset, then SetMainObject must refer to one of these objects. Passing a different type of object results in the selection being ignored and an arbitrary GameObjects is promoted as the main object.  
  
Note: This method returns an error when used in an AssetPostprocessor because the Importer sets the main object later in the import process.
