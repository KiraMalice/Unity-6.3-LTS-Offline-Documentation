---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unwrapping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unwrapping.html"
source_sha256: c8bad77d4185fe4247f46295e792f970aca00f79da45fa4614ea21cc0f6aa8ed
---

# Unwrapping

class in
UnityEditor

## Declaration

```csharp

```

### Description

Utility class for computing mesh UVs.

This class allows you to compute UVs for procedurally generated meshes. Computing UVs is also called "unwrapping".  
  
Additional resources: [Mesh](Mesh.md) class, [Generating Lightmap UVs](../Manual/LightingGiUvs-GeneratingLightmappingUVs.md).

### Static Methods

| Method | Description |
| --- | --- |
| [GeneratePerTriangleUV](Unwrapping.GeneratePerTriangleUV.md) | Will generate per-triangle uv (3 UVs for each triangle) with default settings. |
| [GenerateSecondaryUVSet](Unwrapping.GenerateSecondaryUVSet.md) | Compute a unique UV layout for a Mesh, and store it in Mesh.uv2. |
