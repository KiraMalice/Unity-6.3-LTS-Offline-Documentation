---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.IsPassCompiled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.IsPassCompiled.html"
source_sha256: af8b7c63d2dfb72d4d7b99b4ab350bcad8c9c97c2cbe19077acf93c619ad288a
---

# [ShaderUtil](ShaderUtil.md).IsPassCompiled

## Declaration

```csharp
public static bool IsPassCompiled(Material material,
int pass);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | The Material to check against. |
| pass | The index of the Shader pass to check. |

### Description

Checks if the Shader variant for the given pass in the Material has already been compiled.

The Editor can compile Shaders asynchronously. You can use this method to check if the Editor has already compiled the particular Shader Variant needed for the specific pass of the Material.  
  
Additional resources: :ref::CompilePass, [allowAsyncCompilation](ShaderUtil-allowAsyncCompilation.md), [anythingCompiling](ShaderUtil-anythingCompiling.md), [SetAsyncCompilation](ShaderUtil.SetAsyncCompilation.md), [RestoreAsyncCompilation](ShaderUtil.RestoreAsyncCompilation.md).
