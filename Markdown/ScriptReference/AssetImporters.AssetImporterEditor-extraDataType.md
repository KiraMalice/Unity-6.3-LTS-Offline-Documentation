---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor-extraDataType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor-extraDataType.html"
source_sha256: 8135b406d2b80a9d4b76c15cf006f5ab778caeb24434e424d1d43fd463a53739
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).extraDataType

## Declaration

```csharp
protected Type extraDataType;
```

### Description

Override this property to return a type that inherits from ScriptableObject. This makes the AssetImporterEditor aware of serialized data outside of the Importer, allowing it to handle multi-selection and Apply/Revert button states.

When this property is set, the AssetImporterEditor creates an instance of this type for each [Editor.targets](Editor-targets.md) during Inspector initialization.
This should only be used to manage data that is serialized as part of the asset itself. Refer to [AssetImporterEditor](AssetImporters.AssetImporterEditor.md) for an example.
