---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.RequestScriptCompilationOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.RequestScriptCompilationOptions.html"
source_sha256: d707a122df2a35eb28656910c3b9ca549c40ebbf4a4507767643c1bfb243d1fd
---

# RequestScriptCompilationOptions

enumeration

## Declaration

```csharp

```

### Description

Options for specifying the behavior of [CompilationPipeline.RequestScriptCompilation](Compilation.CompilationPipeline.RequestScriptCompilation.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Compilation.RequestScriptCompilationOptions.None.md) | The default behavior. Unity will only recompile scripts that have changed, or that need recompiling due to changes in settings that affect script compilation. |
| [CleanBuildCache](Compilation.RequestScriptCompilationOptions.CleanBuildCache.md) | Clear all cached build results, resulting in a full rebuild of all scripts. |
