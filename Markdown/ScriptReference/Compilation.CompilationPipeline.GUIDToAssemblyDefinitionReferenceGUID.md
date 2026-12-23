---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GUIDToAssemblyDefinitionReferenceGUID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GUIDToAssemblyDefinitionReferenceGUID.html"
source_sha256: 970156a8956cd37a651aaf69c7865ba6966ab7fdea67e8910b42cd1f2bd6a431
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GUIDToAssemblyDefinitionReferenceGUID

## Declaration

```csharp
public static string GUIDToAssemblyDefinitionReferenceGUID(string guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The given assembly definition file asset GUID. |

### Returns

**string**
The assembly definition file GUID reference for the given asset GUID.

### Description

Converts the given GUID to an assembly definition file GUID reference.

You can store an Assembly Definition File reference as a GUID reference. This utility method converts a GUID string to a GUID reference.
