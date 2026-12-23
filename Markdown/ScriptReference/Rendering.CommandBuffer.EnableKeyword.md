---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.EnableKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.EnableKeyword.html"
source_sha256: 9791abee04940d2efddea39b677d9f0de6ff940696cddeb1a0391acbe303e733
---

# [CommandBuffer](Rendering.CommandBuffer.md).EnableKeyword

## Declaration

```csharp
public void EnableKeyword(ref Rendering.GlobalKeyword keyword);
```

## Declaration

```csharp
public void EnableKeyword(Material material,
ref Rendering.LocalKeyword keyword);
```

## Declaration

```csharp
public void EnableKeyword(ComputeShader computeShader,
ref Rendering.LocalKeyword keyword);
```

## Declaration

```csharp
public void EnableKeyword(Rendering.RayTracingShader rayTracingShader,
ref Rendering.LocalKeyword keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The global or local shader keyword to enable. |
| material | The material on which to enable the local shader keyword. |
| computeShader | The compute shader for which to enable the local shader keyword. |
| rayTracingShader | The ray tracing shader for which to enable the local shader keyword. |

### Description

Adds a command to enable a global or local shader keyword.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [SetKeyword](Rendering.CommandBuffer.SetKeyword.md), [DisableKeyword](Rendering.CommandBuffer.DisableKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [LocalKeyword](Rendering.LocalKeyword.md), [Shader.DisableKeyword](Shader.DisableKeyword.md), [Material.DisableKeyword](Material.DisableKeyword.md), [ComputeShader.DisableKeyword](ComputeShader.DisableKeyword.md), [RayTracingShader.DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md).
