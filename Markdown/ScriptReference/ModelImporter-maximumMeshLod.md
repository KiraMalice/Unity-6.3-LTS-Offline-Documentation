---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-maximumMeshLod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-maximumMeshLod.html"
source_sha256: ecaff4e148f13d829bd0e467c27353f71c347a2fbdaa79135eb2194ddff1db53
---

# [ModelImporter](ModelImporter.md).maximumMeshLod

## Declaration

```csharp
public int maximumMeshLod;
```

### Description

The maximum LOD level index after which the mesh generation stops.

The import process stops after the LOD level index reaches the value of this property. For example, if you set this property to 5, the generated LOD levels will only go up to LOD5. The generation process might stop before the LOD level reaches the value in this property if the stop condition is met.  
  
A negative value means that there is no limit on the number of LOD levels.
