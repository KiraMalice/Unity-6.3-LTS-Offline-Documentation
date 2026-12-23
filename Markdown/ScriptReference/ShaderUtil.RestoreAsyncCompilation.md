---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.RestoreAsyncCompilation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.RestoreAsyncCompilation.html"
source_sha256: a272806c6d750b9a54e1990c4dbe3e5d4b90c3b72553b3e0e7e71cd029eca3d1
---

# [ShaderUtil](ShaderUtil.md).RestoreAsyncCompilation

## Declaration

```csharp
public static void RestoreAsyncCompilation(Rendering.CommandBuffer cmd);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | Target CommandBuffer. |

### Description

Restores the previous Shader compilation mode in this CommandBuffer scope.

The Editor compiles Shader Variants on-demand, the first time rendering requires a particular Shader Variant. By default, asynchronous Shader compilation is only enabled for requests that originate from the Game View or Scene View. With [SetAsyncCompilation](ShaderUtil.SetAsyncCompilation.md), you can add commands to the [CommandBuffer](Rendering.CommandBuffer.md) that control the Shader compilation during the execution of the buffer. With this method, *RestoreAsyncCompilation*, you can restore the previous compilation mode.  
  
Additional resources: [SetAsyncCompilation](ShaderUtil.SetAsyncCompilation.md), [allowAsyncCompilation](ShaderUtil-allowAsyncCompilation.md), [anythingCompiling](ShaderUtil-anythingCompiling.md), [IsPassCompiled](ShaderUtil.IsPassCompiled.md), [CompilePass](ShaderUtil.CompilePass.md).
