---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ExportPackageOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ExportPackageOptions.html"
source_sha256: 1e236b31b25c9ea71fab49f41e6239b926dc4a3ace8c1e47645d288925513b52
---

# ExportPackageOptions

enumeration

## Declaration

```csharp

```

### Description

Export package option. Multiple options can be combined together using the | operator.

Additional resources: [AssetDatabase.ExportPackage](AssetDatabase.ExportPackage.md).

### Properties

| Property | Description |
| --- | --- |
| [Default](ExportPackageOptions.Default.md) | Default mode. Will not include dependencies or subdirectories nor include Library assets unless specifically included in the asset list. |
| [Interactive](ExportPackageOptions.Interactive.md) | The export operation will be run asynchronously and reveal the exported package file in a file browser window after the export is finished. |
| [Recurse](ExportPackageOptions.Recurse.md) | Will recurse through any subdirectories listed and include all assets inside them. |
| [IncludeDependencies](ExportPackageOptions.IncludeDependencies.md) | In addition to the assets paths listed, all dependent assets will be included as well. |
| [IncludeLibraryAssets](ExportPackageOptions.IncludeLibraryAssets.md) | The exported package will include all library assets, ie. the project settings located in the Library folder of the project. |
