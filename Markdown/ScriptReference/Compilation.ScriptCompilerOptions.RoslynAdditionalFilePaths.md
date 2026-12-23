---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.ScriptCompilerOptions.RoslynAdditionalFilePaths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.ScriptCompilerOptions.RoslynAdditionalFilePaths.html"
source_sha256: 3ecb4773ed33b5530eacb3ea6848aaa867145ddafc8d18aa8b11e37960bd6f09
---

# [ScriptCompilerOptions](Compilation.ScriptCompilerOptions.md).RoslynAdditionalFilePaths

## Declaration

```csharp
public string[] RoslynAdditionalFilePaths;
```

### Description

Array of strings representing the paths of any additional files defined for Roslyn analyzers in the current assembly.

To define additional files for Roslyn analyzers and source generators to use, add them to the project `Assets` and name them in the format `Filename.[Analyzer Name].additionalfile`. The `[Analyzer Name]` component is case-sensitive and must match the name of the analyzer the additional file targets. The `Filename` component must not contain a period (`.`) character.  
  
For more information, refer to [Additional files for Roslyn analyzers and source generators](../Manual/roslyn-analyzers-additional-files.md).
