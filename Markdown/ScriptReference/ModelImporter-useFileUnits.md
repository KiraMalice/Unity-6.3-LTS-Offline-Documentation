---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-useFileUnits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-useFileUnits.html"
source_sha256: 0f717a43b542a0226f20e1f3e082c6e23f7a749d453b047df8edfc7ef3cea593
---

# [ModelImporter](ModelImporter.md).useFileUnits

## Declaration

```csharp
public bool useFileUnits;
```

### Description

Detect file units and import as 1FileUnit=1UnityUnit, otherwise it will import as 1cm=1UnityUnit.

This setting is used only for .max files. It was introduced for backwards compatibility:
there is a bug in some FBX 2011 plugins - they fail to pick up file units and export everything
as 1unit=1cm. We fixed that problem by setting the units manually, but that breaks
projects which were built with FBX 2011 plugins already, so useFileUnits was introduced as a
solution. Set it to false if you want to default to centimeters in FBX exporter.  
  
Additional resources: [isUseFileUnitsSupported](ModelImporter-isUseFileUnitsSupported.md).
