---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.ScriptedImporterAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.ScriptedImporterAttribute.html"
source_sha256: 2443bb2fb88f8dd9a5d8a546190ff2fd169bdb707660288b0e1d643993c76515
---

# ScriptedImporterAttribute

class in
UnityEditor.AssetImporters

## Declaration

```csharp

```

### Description

Class attribute used to register a custom asset importer derived from [ScriptedImporter](AssetImporters.ScriptedImporter.md) with Unity's Asset import pipeline.

```csharp
using UnityEngine;
using UnityEditor.AssetImporters;

[ScriptedImporter(version: 1, ext: "sphere", AllowCaching = true)]
public class SphereImporter : ScriptedImporter
{
    public override void OnImportAsset(AssetImportContext ctx)
    {
        // ...
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [AllowCaching](AssetImporters.ScriptedImporterAttribute.AllowCaching.md) | Enable cache server uploads and downloads. |
| [fileExtensions](AssetImporters.ScriptedImporterAttribute-fileExtensions.md) | The list of file name extensions that this scripted importer should handle. |
| [importQueuePriority](AssetImporters.ScriptedImporterAttribute-importQueuePriority.md) | Enables controlling the ordering of asset import based on type. Positive values delay the processing of source asset files while negative values place them earlier in the import process. |
| [overrideFileExtensions](AssetImporters.ScriptedImporterAttribute-overrideFileExtensions.md) | List of file name extensions (not including the leading period character) that the scripted importer can handle in addition to the default file name extension(s). |
| [version](AssetImporters.ScriptedImporterAttribute-version.md) | Importer version number used by the import layer to detect a new version of the importer. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ScriptedImporterAttribute](AssetImporters.ScriptedImporterAttribute-ctor.md) | Use the ScriptedImporter attribute to register a custom importer derived from ScriptedImporter with Unity's Asset import pipeline. |
