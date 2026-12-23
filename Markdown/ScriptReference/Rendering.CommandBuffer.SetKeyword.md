---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetKeyword.html"
source_sha256: d6b131a4b3168912f6de9d37a0d24717344249e6f3dc36d43dcf15e7b016ada4
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetKeyword

## Declaration

```csharp
public void SetKeyword(ref Rendering.GlobalKeyword keyword,
bool value);
```

## Declaration

```csharp
public void SetKeyword(Material material,
ref Rendering.LocalKeyword keyword,
bool value);
```

## Declaration

```csharp
public void SetKeyword(ComputeShader computeShader,
ref Rendering.LocalKeyword keyword,
bool value);
```

## Declaration

```csharp
public void SetKeyword(Rendering.RayTracingShader rayTracingShader,
ref Rendering.LocalKeyword keyword,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The local or global shader keyword to set the state for. |
| material | The material for which to set the state of the local shader keyword. |
| computeShader | The compute shader for which to set the state of the local shader keyword. |
| value | The state to set the shader keyword state to. |
| rayTracingShader | The ray tracing shader for which to set the state of the local shader keyword. |

### Description

Adds a command to set the state of a global or local shader keyword.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [DisableKeyword](Rendering.CommandBuffer.DisableKeyword.md), [EnableKeyword](Rendering.CommandBuffer.EnableKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [LocalKeyword](Rendering.LocalKeyword.md), [Shader.SetKeyword](Shader.SetKeyword.md), [Material.SetKeyword](Material.SetKeyword.md), [ComputeShader.SetKeyword](ComputeShader.SetKeyword.md), [RayTracingShader.SetKeyword](Rendering.RayTracingShader.SetKeyword.md).
