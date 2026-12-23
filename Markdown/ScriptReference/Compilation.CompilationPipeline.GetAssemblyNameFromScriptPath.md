---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetAssemblyNameFromScriptPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetAssemblyNameFromScriptPath.html"
source_sha256: 4f37812582e6ac5b332af3b130a2b73f5e94467510b9ea449d28d1f302475138
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetAssemblyNameFromScriptPath

## Declaration

```csharp
public static string GetAssemblyNameFromScriptPath(string sourceFilePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceFilePath | Source (script) path. |

### Returns

**string**
Assembly name.

### Description

Returns the assembly name for a source (script) path. Returns null if there is no assembly name for the given script path.
