---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetAssemblyRootNamespaceFromScriptPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetAssemblyRootNamespaceFromScriptPath.html"
source_sha256: ae4b470f161e9880527f3a6583b9b355cba12d67f83bd7d81041edc32883956b
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetAssemblyRootNamespaceFromScriptPath

## Declaration

```csharp
public static string GetAssemblyRootNamespaceFromScriptPath(string sourceFilePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceFilePath | Source (script) file path. |

### Returns

**string**
Returns the root namespace for the given script. If there is no root namespace defined for the script, it returns null.

### Description

Gets the root namespace associated with the given script path.

This method gets the root namespace associated with the given script path. If there is an assembly definition file associated to the given script, the root namespace defined is returned, otherwise the C# project Root Namespace in project settings is returned.
