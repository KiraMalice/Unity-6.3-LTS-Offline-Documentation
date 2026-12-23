---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPostprocessMeshHierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPostprocessMeshHierarchy.html"
source_sha256: d0bf2a81e7a29ac986aa1497d1597a62489c921d9c8598a15056f1700ba769ea
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPostprocessMeshHierarchy(GameObject)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The root GameObject of the imported Asset. |

### Description

This function is called when a new transform hierarchy has finished importing.

The ModelImporter calls this function for every root transform hierarchy in the source model file. This lets you change each root transform hierarchy before other artifacts are imported, such as the avatar or animation clips.  
  
If this function destroys the root hierarchy, any associated animation clips are not imported.
