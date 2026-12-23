---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.ScriptedImporterAttribute-importQueuePriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.ScriptedImporterAttribute-importQueuePriority.html"
source_sha256: 67ef4b098d46cbe2640e0ca7511f45be28ac3b05532c2046a9c55ec476b432e3
---

# [ScriptedImporterAttribute](AssetImporters.ScriptedImporterAttribute.md).importQueuePriority

## Declaration

```csharp
public int importQueuePriority;
```

### Description

Enables controlling the ordering of asset import based on type. Positive values delay the processing of source asset files while negative values place them earlier in the import process.

This allows for basic dependency of asset imports. For example, having a custom asset type that must be run after all image files have been imported or after another type of custom importer has executed.   
Useful values range between -3000 and greater than zero. Negative values allow the execution to occur before native importers are run (each native type has its own queue order).
