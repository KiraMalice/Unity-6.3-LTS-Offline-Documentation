---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.ScriptedImporterAttribute-version.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.ScriptedImporterAttribute-version.html"
source_sha256: ed9ced53377e246bae31189bb8fd1a213562921a2d3158e4342b428211380366
---

# [ScriptedImporterAttribute](AssetImporters.ScriptedImporterAttribute.md).version

## Declaration

```csharp
public int version;
```

### Description

Importer version number used by the import layer to detect a new version of the importer.

The import layer uses this version number to trigger re-imports when there is a new version and apply the latest changes made to the scripted importer.

```csharp
using UnityEngine;
using UnityEditor.AssetImporters;

[ScriptedImporter(1, "sphere")]
public class SphereImporter : ScriptedImporter
{
    public override void OnImportAsset(AssetImportContext ctx)
    {
        // ...
    }
}
```
