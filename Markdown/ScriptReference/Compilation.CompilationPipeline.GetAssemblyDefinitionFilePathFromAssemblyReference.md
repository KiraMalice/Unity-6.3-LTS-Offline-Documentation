---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromAssemblyReference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromAssemblyReference.html"
source_sha256: fd744a4a7ea8af728239eb1669bd41690b92f496ecb514729ef2b6052f5a77a7
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetAssemblyDefinitionFilePathFromAssemblyReference

## Declaration

```csharp
public static string GetAssemblyDefinitionFilePathFromAssemblyReference(string reference);
```

### Parameters

| Parameter | Description |
| --- | --- |
| reference | The assembly definition file GUID or assembly name reference. |

### Returns

**string**
The file path of the given assembly definition file.

### Description

Returns the assembly definition file path for an Assembly Definition File GUID or assembly name reference. Returns null if there is no assembly definition file for the given assembly reference.

This utilty method should be used instead of [CompilationPipeline.GetAssemblyDefinitionFilePathFromAssemblyName](Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromAssemblyName.md) for Assembly Definition File references, as it supports both assembly name and GUID based references.
