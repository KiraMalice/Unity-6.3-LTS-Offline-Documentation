---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromScriptPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromScriptPath.html"
source_sha256: c6d5de5d08666ba7c19027b6dab9b63da629e4e130195aee84657975624468cf
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetAssemblyDefinitionFilePathFromScriptPath

## Declaration

```csharp
public static string GetAssemblyDefinitionFilePathFromScriptPath(string sourceFilePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceFilePath | Source (script) file path. |

### Returns

**string**
File path of assembly definition file.

### Description

Returns the assembly definition file path for a source (script) path. Returns null if there is no assembly definition file for the given script path.
