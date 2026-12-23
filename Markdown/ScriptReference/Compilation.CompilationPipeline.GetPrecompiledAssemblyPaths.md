---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetPrecompiledAssemblyPaths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetPrecompiledAssemblyPaths.html"
source_sha256: aaf6023e16ae6920557525a619cd5de21286fe21d4565292c7c7600a8eaa5ed5
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetPrecompiledAssemblyPaths

## Declaration

```csharp
public static string[] GetPrecompiledAssemblyPaths(Compilation.CompilationPipeline.PrecompiledAssemblySources precompiledAssemblySources);
```

### Parameters

| Parameter | Description |
| --- | --- |
| precompiledAssemblySources | Determines which assembly paths will be returned. |

### Returns

**string[]**
An array of paths to precompiled assemblies.

### Description

Returns the paths to the precompiled assemblies which are included when building editor assemblies and match any of the given PrecompiledAssemblySources.
