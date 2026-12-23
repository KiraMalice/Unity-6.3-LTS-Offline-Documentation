---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetDefinesFromAssemblyName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetDefinesFromAssemblyName.html"
source_sha256: 9e9043caacbae0b94ece484b408ba4587924b4b489400d7a34978a8afb39511c
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetDefinesFromAssemblyName

## Declaration

```csharp
public static string[] GetDefinesFromAssemblyName(string assemblyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assemblyName | The name of the assembly without the extension. |

### Returns

**string[]**
A string array of #define directives declared for the assembly. Returns null if the assembly is not found.

### Description

Lists all the #define directives used to compile the specified assembly.

Additional resources: [Assembly](Compilation.Assembly.md), [CompilationPipeline](Compilation.CompilationPipeline.md).
