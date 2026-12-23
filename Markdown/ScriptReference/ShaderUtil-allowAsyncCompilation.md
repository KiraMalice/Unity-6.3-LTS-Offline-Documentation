---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil-allowAsyncCompilation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil-allowAsyncCompilation.html"
source_sha256: b211856adeef7938a275abe0e7c02eba225bf70ee3546b23cfd37706c96b9949
---

# [ShaderUtil](ShaderUtil.md).allowAsyncCompilation

## Declaration

```csharp
public static bool allowAsyncCompilation;
```

### Description

When true, asynchronous Shader compilation is allowed at the current call site.

The Editor compiles Shader Variants on-demand, the first time rendering requires a particular Shader Variant. By default, asynchronous Shader compilation is only enabled for requests that originate from the Game View or Scene View. With this property, you can control the compilation more precisely. For example, you can allow asynchronous compilation for custom Editor tools. You can also force synchronous compilation on parts of rendering where asynchronous compilation would be used by default. This property takes effect immediately. For [CommandBuffer](Rendering.CommandBuffer.md) based control, see [SetAsyncCompilation](ShaderUtil.SetAsyncCompilation.md).  
  
Additional resources: [SetAsyncCompilation](ShaderUtil.SetAsyncCompilation.md), [RestoreAsyncCompilation](ShaderUtil.RestoreAsyncCompilation.md), [anythingCompiling](ShaderUtil-anythingCompiling.md), [IsPassCompiled](ShaderUtil.IsPassCompiled.md), [CompilePass](ShaderUtil.CompilePass.md).
