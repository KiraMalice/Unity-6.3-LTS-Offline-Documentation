---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRandomWriteTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRandomWriteTarget.html"
source_sha256: 9a9a213282f3c3e33632e6d845a395e6f6accc25fec723ffba38f6e4e58ff5f0
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRandomWriteTarget

## Declaration

```csharp
public void SetRandomWriteTarget(int index,
Rendering.RenderTargetIdentifier rt);
```

## Declaration

```csharp
public void SetRandomWriteTarget(int index,
ComputeBuffer buffer,
bool preserveCounterValue);
```

## Declaration

```csharp
public void SetRandomWriteTarget(int index,
ComputeBuffer buffer);
```

## Declaration

```csharp
public void SetRandomWriteTarget(int index,
GraphicsBuffer buffer,
bool preserveCounterValue);
```

## Declaration

```csharp
public void SetRandomWriteTarget(int index,
GraphicsBuffer buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the random write target in the shader. |
| buffer | Buffer to set as the write target. |
| preserveCounterValue | Whether to leave the append/consume counter value unchanged. |
| rt | RenderTargetIdentifier to set as the write target. |

### Description

Set random write target for [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level pixel shaders.

This is the CommandBuffer equivalent of [Graphics.SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md). The same limitations and exceptions apply to this call as to [Graphics.SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md).
