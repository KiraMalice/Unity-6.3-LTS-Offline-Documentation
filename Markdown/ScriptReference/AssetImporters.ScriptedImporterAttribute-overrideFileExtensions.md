---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.ScriptedImporterAttribute-overrideFileExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.ScriptedImporterAttribute-overrideFileExtensions.html"
source_sha256: d80041d3902df503fb04e6ea268d1baf722a45e5209c92577360138b41b96a02
---

# [ScriptedImporterAttribute](AssetImporters.ScriptedImporterAttribute.md).overrideFileExtensions

## Declaration

```csharp
public string[] overrideFileExtensions;
```

### Description

List of file name extensions (not including the leading period character) that the scripted importer can handle in addition to the default file name extension(s).

This Importer is registered as a Override Importer candidate for all files with an extensions included in this list.
Casing is ignored. "EXT" is equivalent to "ext" and registers the Default Importer on files with "EXT" or "ext" extensions.
All extensions already listed in the fileExtensions property are ignored.
Use AssetDatabase.GetAvailableImporterOverrides to get a list of available Importers for a specific asset.
The active Importer for a given asset can be set by (a) selecting the importer from the **Importer** drop-down menu in the **AssetImporter** Inspector; or (b) via scripting with the [AssetDatabase.SetImporterOverride](AssetDatabase.SetImporterOverride.md) method.  
  
 Note : Composite extensions are considered during the registration of Override Importer candidates. For example, an importer registered with "composite.extension" will not qualify as a candidate for an asset file named "filename.othercomposite.extension".
Priority is given to the composite extension with the closest match.
