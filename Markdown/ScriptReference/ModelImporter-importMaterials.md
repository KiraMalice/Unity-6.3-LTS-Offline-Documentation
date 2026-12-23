---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-importMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-importMaterials.html"
source_sha256: 10cafea0f258f8381b02d4538bc172d17e23f3d5032b0a6241602648889e423f
---

**Removed**

# [ModelImporter](ModelImporter.md).importMaterials

## Declaration

```csharp
Obsolete 

public bool importMaterials;
```

### Description

Import materials from file.

When set to false ModelImporter will use default material (Default-Diffuse.mat) instead of imported materials,
otherwise it will find existing or create new materials based on [materialName](ModelImporter-materialName.md) and [materialSearch](ModelImporter-materialSearch.md) options.  
  
Additional resources: [materialName](ModelImporter-materialName.md), [materialSearch](ModelImporter-materialSearch.md) options.
