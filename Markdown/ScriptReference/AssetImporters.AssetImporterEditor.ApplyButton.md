---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.ApplyButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.ApplyButton.html"
source_sha256: 0e5d8a67f74e27d36fb6ff940e2fc34e85631828041514bf60a329207e6c0846
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).ApplyButton

## Declaration

```csharp
protected bool ApplyButton();
```

### Returns

**bool**
Returns true if the new settings were successfully applied.

### Description

Implements the 'Apply' button of the Inspector.

The Apply button saves changes made to the setting values in your custom importer. Then, it re-imports the asset with the applied settings.
