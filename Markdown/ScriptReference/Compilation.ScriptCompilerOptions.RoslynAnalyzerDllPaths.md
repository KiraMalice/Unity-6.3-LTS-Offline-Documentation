---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.ScriptCompilerOptions.RoslynAnalyzerDllPaths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.ScriptCompilerOptions.RoslynAnalyzerDllPaths.html"
source_sha256: 2802bd31a71e3b83f751bc2928f52c532ff71177ff15f564e507275393cae41a
---

# [ScriptCompilerOptions](Compilation.ScriptCompilerOptions.md).RoslynAnalyzerDllPaths

## Declaration

```csharp
public string[] RoslynAnalyzerDllPaths;
```

### Description

Stores the paths to the .dll files.

RoslynAnalyzerDllPaths contain either relative or absolute paths, for example C:\MyUnityProject\Assets\MyRoslynAnalyzer.dll, or Assets\MyRoslynAnalyzer.dll. Your Unity project is compiled with these Roslyn analyzers. To use Roslyn analyzers in a Unity project, save the analyzer .dll files inside the Assets folder (or any of its nested folders), and give them the label RoslynAnalyzer.
