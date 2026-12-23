---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-isReadable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-isReadable.html"
source_sha256: 1dd61800ff8fd1f77adbd185e942495ac5a50dffd5c03ecac2ffbaac7ac07e57
---

# [ModelImporter](ModelImporter.md).isReadable

## Declaration

```csharp
public bool isReadable;
```

### Description

Are mesh vertices and indices accessible from script?

Making a mesh readable will keep two copies of it in memory, one for rendering and one
in system memory for script access. Setting isReadable to false therefore saves memory.
Scaling a mesh with different amounts along the three axes (i.e. non-uniform scaling)
requires the mesh to be readable for correct lighting.  
  
In the Unity editor access is always permitted when not in play mode.
