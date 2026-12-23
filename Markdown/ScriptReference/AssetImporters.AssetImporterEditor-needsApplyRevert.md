---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor-needsApplyRevert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor-needsApplyRevert.html"
source_sha256: 5393be432eb30d4d0bed8c7325034f218b6e9c6700aec5167069af288709ef92
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).needsApplyRevert

## Declaration

```csharp
protected bool needsApplyRevert;
```

### Description

Whether the ApplyRevertGUI method is required to draw in the Inspector.

Most Importers expose settings that are changed by users and require the Apply/Revert button to be pressed to update settings changes.
Some Importers, such as MonoScriptImporter, do not expose settings and do not require the use of the ApplyRevertGUI method to update changes.
In the cases where ApplyRevertGUI is not required, you can override needApplyRevert to return false. This avoids unnecessary checks on assets that the Importer Inspector performs when it is closed.
