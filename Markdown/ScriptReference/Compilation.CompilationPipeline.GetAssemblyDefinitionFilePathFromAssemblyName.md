---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromAssemblyName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromAssemblyName.html"
source_sha256: 27e4b59bc181dca89875c81e21f08d43e1bd854cba81610985dbd4f670cc14fa
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetAssemblyDefinitionFilePathFromAssemblyName

## Declaration

```csharp
public static string GetAssemblyDefinitionFilePathFromAssemblyName(string assemblyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assemblyName | Assembly name. |

### Returns

**string**
File path of assembly definition file.

### Description

Returns the assembly definition file path from an assembly name. Returns null if there is no assembly definition file for the given assembly name.
