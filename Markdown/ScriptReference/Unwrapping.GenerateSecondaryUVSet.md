---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unwrapping.GenerateSecondaryUVSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unwrapping.GenerateSecondaryUVSet.html"
source_sha256: dd8127752173c87f19e91c247b4d503636e306152ce19d8fa08553ab1c7e045f
---

# [Unwrapping](Unwrapping.md).GenerateSecondaryUVSet

## Declaration

```csharp
public static bool GenerateSecondaryUVSet(Mesh src);
```

## Declaration

```csharp
public static bool GenerateSecondaryUVSet(Mesh src,
UnwrapParam settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The Mesh to update. |
| settings | Settings that configure the calculation. |

### Returns

**bool**
Returns true if the calculation succeeded. Otherwise, returns false.

### Description

Compute a unique UV layout for a Mesh, and store it in [Mesh.uv2](Mesh-uv2.md).

When you import a model asset, you can instruct Unity to compute a lightmap UV layout for it using [[ModelImporter-generateSecondaryUV]] or the [Model Import Settings Inspector](../Manual/class-FBXImporter.md). This function allows you to do the same to procedurally generated meshes.  
  
If this process requires multiple UV charts to flatten the the mesh, the mesh might contain more vertices than before. If the mesh uses 16-bit indices (see [Mesh.indexFormat](Mesh-indexFormat.md)) and the process would result in more vertices than are possible to use with 16-bit indices, this function fails and returns `false`.  
  
Additional resources: [Mesh](Mesh.md) class, [ModelImporter](ModelImporter.md) class, [Generating Lightmap UVs](../Manual/LightingGiUvs-GeneratingLightmappingUVs.md).
