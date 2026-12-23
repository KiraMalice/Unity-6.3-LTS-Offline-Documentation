---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId-assetGUID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId-assetGUID.html"
source_sha256: fe71187bdc6b855dd2ca9eed5639bdbf6c53a7598ce3eb83bce3a936e5d27dcc
---

# [GlobalObjectId](GlobalObjectId.md).assetGUID

## Declaration

```csharp
public GUID assetGUID;
```

### Description

The GUID for the asset that the referenced object belongs to.

The `assetGUID` constitutes the `{a}` element in the string representation of a `GlobalObjectId`, the format of which is:  
  
`GlobalObjectId_V1-{i}-{a}-{l}-{p}`  
  
The GUID is a globally unique identifier that Unity assigns to every newly discovered asset. For more information, refer to [Asset Metadata](../Manual/AssetMetadata.md) in the Manual.  
  
Additional resources: [AssetDatabase.AssetPathToGUID](AssetDatabase.AssetPathToGUID.md), [AssetDatabase.GUIDToAssetPath](AssetDatabase.GUIDToAssetPath.md), [AssetDatabase.TryGetGUIDAndLocalFileIdentifier](AssetDatabase.TryGetGUIDAndLocalFileIdentifier.md)
