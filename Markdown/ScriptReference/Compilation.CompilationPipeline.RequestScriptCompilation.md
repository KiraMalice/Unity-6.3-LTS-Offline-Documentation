---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.RequestScriptCompilation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.RequestScriptCompilation.html"
source_sha256: 370e4a7201439c31f20015abb268da785917d216b595da56a94ea334fcb99f02
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).RequestScriptCompilation

## Declaration

```csharp
public static void RequestScriptCompilation();
```

## Declaration

```csharp
public static void RequestScriptCompilation(Compilation.RequestScriptCompilationOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | Optional parameter to specify whether the Editor should clear the build cache before compilation. |

### Description

Allows you to request that the Editor recompile scripts in the project.

When you call this method, the Unity Editor checks whether there have been any changes to scripts, or to settings affecting script compilation, and recompiles those scripts which require it.  
  
After the compilation, if the compilation was successful, the Editor reloads all assemblies.
If you want to force recompilation of all scripts, even if there are no changes, you can pass [RequestScriptCompilationOptions.CleanBuildCache](Compilation.RequestScriptCompilationOptions.CleanBuildCache.md) for the options parameter.  
  
You might want to force recompilation of all scripts in the following situations:

- If you have a successful compilation, but want to see all compiler warnings again.
- If you have a setup where the compilation pipeline takes input from files that Unity cannot track (this is possible in rare circumstances when using response files).
- If there is a bug or suspected bug in the compilation pipeline causing it to not pick up changes.
