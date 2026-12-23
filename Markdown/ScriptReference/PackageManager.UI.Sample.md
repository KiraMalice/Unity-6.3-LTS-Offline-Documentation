---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.UI.Sample.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.UI.Sample.html"
source_sha256: feab8a117e120fc3d6ee8ed813936e04a91b7c0a6af9d723b927cb85e663a3eb
---

# Sample

struct in
UnityEditor.PackageManager.UI

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Struct for a package's sample, which is accessible from the Details panel of the Package Manager window.

### Properties

| Property | Description |
| --- | --- |
| [description](PackageManager.UI.Sample-description.md) | The description of the package sample. |
| [displayName](PackageManager.UI.Sample-displayName.md) | The display name of the package sample. |
| [importPath](PackageManager.UI.Sample-importPath.md) | The full path to where the sample will be imported, under the project assets folder. |
| [interactiveImport](PackageManager.UI.Sample-interactiveImport.md) | Indicates whether to show the import window when importing a sample that is an asset package (a .unitypackage file). |
| [isImported](PackageManager.UI.Sample-isImported.md) | Indicates if the sample has already been imported. |
| [resolvedPath](PackageManager.UI.Sample-resolvedPath.md) | The full path to where the sample is on disk, inside the package that contains the sample. |

### Public Methods

| Method | Description |
| --- | --- |
| [Import](PackageManager.UI.Sample.Import.md) | Imports the package sample into the `Assets` folder. |

### Static Methods

| Method | Description |
| --- | --- |
| [FindByPackage](PackageManager.UI.Sample.FindByPackage.md) | Finds a list of samples in a package based on a specific version. |
