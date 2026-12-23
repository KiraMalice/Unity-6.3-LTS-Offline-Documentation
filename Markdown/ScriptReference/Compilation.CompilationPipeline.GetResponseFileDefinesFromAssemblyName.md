---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetResponseFileDefinesFromAssemblyName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetResponseFileDefinesFromAssemblyName.html"
source_sha256: 8b667e452a198cf7818f9cb8a570c559b47d4ec05e1f1ea6a5bf02b684f8504a
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetResponseFileDefinesFromAssemblyName

## Declaration

```csharp
public static string[] GetResponseFileDefinesFromAssemblyName(string assemblyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assemblyName | The name of the assembly without the extension. |

### Returns

**string[]**
A string array of #define directives declared for the assembly. Returns null if the assembly is not found.

### Description

Lists all the #define directives used to compile the specified assembly, that is from a Response File.

Additional resources: [Assembly](Compilation.Assembly.md), [CompilationPipeline](Compilation.CompilationPipeline.md).
