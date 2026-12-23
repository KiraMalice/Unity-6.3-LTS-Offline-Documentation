---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.Apply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.Apply.html"
source_sha256: 747f6cfaafcb677d98cd3c0a36763312fd46951c04239042356816c2b199d232
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).Apply

## Declaration

```csharp
protected void Apply();
```

### Description

Saves any changes from the Editor's control into the asset's import settings object.

Can be overridden as required. Gets called when changes to settings are being applied.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.AssetImporters;

public class ExampleScript : AssetImporterEditor
{
    protected override void Apply()
    {
        base.Apply();
        Debug.Log("The Importer has been applied.");
    }
}
```
