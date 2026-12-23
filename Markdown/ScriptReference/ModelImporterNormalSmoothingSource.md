---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterNormalSmoothingSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterNormalSmoothingSource.html"
source_sha256: 5ec7918c039040379353bd26c4ab886eb2b31ae4a79c1e91ce39a1ce5ad832a1
---

# ModelImporterNormalSmoothingSource

enumeration

## Declaration

```csharp

```

### Description

Source of smoothing information for calculation of normals in [ModelImporter](ModelImporter.md).

Describes how Unity calculates whether edges have hard or smooth normals (from smoothing groups or the angle between faces). By default, Unity uses smoothing groups if they are present. If not, it uses angles.  
  
 Additional resources: [ModelImporter.normalSmoothingSource](ModelImporter-normalSmoothingSource.md), [Mesh.normals](Mesh-normals.md).

### Properties

| Property | Description |
| --- | --- |
| [PreferSmoothingGroups](ModelImporterNormalSmoothingSource.PreferSmoothingGroups.md) | Use smoothing groups if they are present in the Model file, otherwise use angle (default). |
| [FromSmoothingGroups](ModelImporterNormalSmoothingSource.FromSmoothingGroups.md) | Use smoothing groups to determine which edges are smooth and which are hard. |
| [FromAngle](ModelImporterNormalSmoothingSource.FromAngle.md) | Use the angle between adjacent faces to determine if an edge is smooth or hard. |
| [None](ModelImporterNormalSmoothingSource.None.md) | Do not create hard edges. |
