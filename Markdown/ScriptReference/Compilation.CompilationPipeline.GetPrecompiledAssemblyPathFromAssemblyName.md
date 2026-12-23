---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetPrecompiledAssemblyPathFromAssemblyName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetPrecompiledAssemblyPathFromAssemblyName.html"
source_sha256: 99c687480a48c697672138eaca824ffd1220082a10dbba804175c4e7cededdde
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetPrecompiledAssemblyPathFromAssemblyName

## Declaration

```csharp
public static string GetPrecompiledAssemblyPathFromAssemblyName(string assemblyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assemblyName | Assembly name. |

### Returns

**string**
File path of precompiled assembly.

### Description

Returns the Assembly file path from an assembly name. Returns null if there is no Precompiled Assembly name match.
