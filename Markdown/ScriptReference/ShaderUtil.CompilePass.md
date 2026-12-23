---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.CompilePass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.CompilePass.html"
source_sha256: 91be78d69802684a15e0e55c4608416710360fb587aafa6b7bebc8c71d3b8b7f
---

# [ShaderUtil](ShaderUtil.md).CompilePass

## Declaration

```csharp
public static void CompilePass(Material material,
int pass,
bool forceSync);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | Target Material. |
| pass | Index of the target Shader pass. |
| forceSync | Forces the script execution to wait until the compilation has finished. Optional. |

### Description

Request the Editor to compile the Shader Variant needed for the specific pass of the given Material.

Additional resources: [IsPassCompiled](ShaderUtil.IsPassCompiled.md), [allowAsyncCompilation](ShaderUtil-allowAsyncCompilation.md), [anythingCompiling](ShaderUtil-anythingCompiling.md), [SetAsyncCompilation](ShaderUtil.SetAsyncCompilation.md), [RestoreAsyncCompilation](ShaderUtil.RestoreAsyncCompilation.md).
