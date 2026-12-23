---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImportContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImportContext.html"
source_sha256: ff05b0a6be9e7e6069e83422e8f607026a279272be6687056ba1e09f9ea6c0a6
---

# AssetImportContext

class in
UnityEditor.AssetImporters

## Declaration

```csharp

```

### Description

Defines the import context for scripted importers during an import event.

This class carries both input and output information for the OnImportAsset() task.

### Properties

| Property | Description |
| --- | --- |
| [assetPath](AssetImporters.AssetImportContext-assetPath.md) | The path of the source asset file to be imported. |
| [mainObject](AssetImporters.AssetImportContext-mainObject.md) | The main object set on the AssetImportContext. |
| [selectedBuildTarget](AssetImporters.AssetImportContext-selectedBuildTarget.md) | Returns the current build target and creates a dependency on the target platform within a scripted importer. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddObjectToAsset](AssetImporters.AssetImportContext.AddObjectToAsset.md) | Adds an object to the result of the import operation. |
| [DependsOnArtifact](AssetImporters.AssetImportContext.DependsOnArtifact.md) | Setup artifact dependency to an asset. |
| [DependsOnCustomDependency](AssetImporters.AssetImportContext.DependsOnCustomDependency.md) | Allows you to specify that an Asset has a custom dependency. |
| [DependsOnSourceAsset](AssetImporters.AssetImportContext.DependsOnSourceAsset.md) | Allows you to specify that an Asset depends directly on the source file of another Asset (as opposed to the import result of another asset). |
| [GetArtifactFilePath](AssetImporters.AssetImportContext.GetArtifactFilePath.md) | Returns the path of the Artifact file that was created by another importer, and adds a dependency to that file. |
| [GetObjects](AssetImporters.AssetImportContext.GetObjects.md) | Gets the list of objects set on the AssetImportContext. |
| [GetOutputArtifactFilePath](AssetImporters.AssetImportContext.GetOutputArtifactFilePath.md) | Returns the path where to write a new Artifact File with the given fileName. |
| [GetReferenceToAssetMainObject](AssetImporters.AssetImportContext.GetReferenceToAssetMainObject.md) | Returns the main asset from the given path (if it exists) and automatically adds a dependency on its path if it is the main asset type. |
| [LogImportError](AssetImporters.AssetImportContext.LogImportError.md) | Logs an error message encountered during import. |
| [LogImportWarning](AssetImporters.AssetImportContext.LogImportWarning.md) | Logs a warning message encountered during import. |
| [SetMainObject](AssetImporters.AssetImportContext.SetMainObject.md) | Sets the main object for import. |
