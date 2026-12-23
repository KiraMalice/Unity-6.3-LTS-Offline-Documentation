---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalBuffer.html"
source_sha256: 47f9d791674fdbb45f156a6c22a5d3f5032a83e2fdc7b81e3492bab5cbc3ccaa
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalBuffer

## Declaration

```csharp
public void SetGlobalBuffer(string name,
ComputeBuffer value);
```

## Declaration

```csharp
public void SetGlobalBuffer(int nameID,
ComputeBuffer value);
```

## Declaration

```csharp
public void SetGlobalBuffer(string name,
GraphicsBuffer value);
```

## Declaration

```csharp
public void SetGlobalBuffer(int nameID,
GraphicsBuffer value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |
| value | The buffer to set. |

### Description

Add a "set global shader buffer property" command.

When the command buffer will be executed, a global shader buffer property will be set at this point. The effect is as if [Shader.SetGlobalBuffer](Shader.SetGlobalBuffer.md) was called.
