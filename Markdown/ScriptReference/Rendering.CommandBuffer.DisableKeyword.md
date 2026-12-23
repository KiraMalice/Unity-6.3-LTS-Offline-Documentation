---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DisableKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DisableKeyword.html"
source_sha256: c2b9361afeac4f13a0ad74bdc3d1f013ae3bdd794c54bb1daa557df38dbdfd02
---

# [CommandBuffer](Rendering.CommandBuffer.md).DisableKeyword

## Declaration

```csharp
public void DisableKeyword(ref Rendering.GlobalKeyword keyword);
```

## Declaration

```csharp
public void DisableKeyword(Material material,
ref Rendering.LocalKeyword keyword);
```

## Declaration

```csharp
public void DisableKeyword(ComputeShader computeShader,
ref Rendering.LocalKeyword keyword);
```

## Declaration

```csharp
public void DisableKeyword(Rendering.RayTracingShader rayTracingShader,
ref Rendering.LocalKeyword keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The global or local shader keyword to disable. |
| material | The material on which to disable the local shader keyword. |
| computeShader | The compute shader for which to disable the local shader keyword. |
| rayTracingShader | The ray tracing shader for which to disable the local shader keyword. |

### Description

Adds a command to disable a global or local shader keyword.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [SetKeyword](Rendering.CommandBuffer.SetKeyword.md), [EnableKeyword](Rendering.CommandBuffer.EnableKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [LocalKeyword](Rendering.LocalKeyword.md), [Shader.DisableKeyword](Shader.DisableKeyword.md), [Material.DisableKeyword](Material.DisableKeyword.md), [ComputeShader.DisableKeyword](ComputeShader.DisableKeyword.md), [RayTracingShader.DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md).
