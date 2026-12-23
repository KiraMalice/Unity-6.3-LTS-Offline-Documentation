---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.ParseResponseFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.ParseResponseFile.html"
source_sha256: 08a4c2ff252f7b010605f783535e34aaa80b8249a0b16abd7ce4df7477647034
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).ParseResponseFile

## Declaration

```csharp
public static Compilation.ResponseFileData ParseResponseFile(string relativePath,
string projectDirectory,
string[] systemReferenceDirectories);
```

### Parameters

| Parameter | Description |
| --- | --- |
| relativePath | The path to the response file to be parsed. |
| projectDirectory | The absolute path to the root of the Project directory in which the response file is located. |
| systemReferenceDirectories | Array of directories containing system reference libraries. |

### Returns

**ResponseFileData**
Describes the content of the response file that was parsed. Errors, defines, etc.

### Description

Retrieves the [ResponseFileData](Compilation.ResponseFileData.md) describing the content of the response file.
