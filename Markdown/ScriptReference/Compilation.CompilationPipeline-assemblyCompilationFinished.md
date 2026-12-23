---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline-assemblyCompilationFinished.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline-assemblyCompilationFinished.html"
source_sha256: c9e09ed96092421019a239b6397e89476e6ecf385c5f212fa0c28ea9743ce87e
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).assemblyCompilationFinished

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | First parameter is the output assembly path. Second parameter are the compiler messages. |

### Description

An event that is invoked on the main thread when compilation of an assembly finishes.

Compiler messages can be checked to see if there are any build warnings and errors. Assembly build failed if there any build errors.
