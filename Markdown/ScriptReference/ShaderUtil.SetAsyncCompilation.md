---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.SetAsyncCompilation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.SetAsyncCompilation.html"
source_sha256: 2f6250da411f2e28868508406d5ec01b3051bd38d5c4cf0b51365c1790db5906
---

# [ShaderUtil](ShaderUtil.md).SetAsyncCompilation

## Declaration

```csharp
public static void SetAsyncCompilation(Rendering.CommandBuffer cmd,
bool allow);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | Target CommandBuffer. |
| allow | Is async Shader compilation allowed or not. |

### Description

Adds shader compilation mode command in the CommandBuffer.

The Editor compiles Shader Variants on-demand, the first time rendering requires a particular Shader Variant. By default, asynchronous Shader compilation is only enabled for requests that originate from the Game View or Scene View. With this method, you can add commands to [CommandBuffer](Rendering.CommandBuffer.md) that control the Shader compilation during the execution of the buffer. This lets you disable and enable asynchronous compilation on specific parts of rendering, both for Game View, Scene View and other Views, for example custom tools.
To restore the previous compilation mode, see [RestoreAsyncCompilation](ShaderUtil.RestoreAsyncCompilation.md).  
  
Additional resources: [RestoreAsyncCompilation](ShaderUtil.RestoreAsyncCompilation.md), [allowAsyncCompilation](ShaderUtil-allowAsyncCompilation.md), [anythingCompiling](ShaderUtil-anythingCompiling.md), [IsPassCompiled](ShaderUtil.IsPassCompiled.md), [CompilePass](ShaderUtil.CompilePass.md).
