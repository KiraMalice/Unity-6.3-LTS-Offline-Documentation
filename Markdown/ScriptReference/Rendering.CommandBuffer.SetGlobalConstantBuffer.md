---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalConstantBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalConstantBuffer.html"
source_sha256: 55340792229caad32181559809e61ead27b45ce1c115c31cec215237ee0ebb31
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalConstantBuffer

## Declaration

```csharp
public void SetGlobalConstantBuffer(ComputeBuffer buffer,
string name,
int offset,
int size);
```

## Declaration

```csharp
public void SetGlobalConstantBuffer(ComputeBuffer buffer,
int nameID,
int offset,
int size);
```

## Declaration

```csharp
public void SetGlobalConstantBuffer(GraphicsBuffer buffer,
string name,
int offset,
int size);
```

## Declaration

```csharp
public void SetGlobalConstantBuffer(GraphicsBuffer buffer,
int nameID,
int offset,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the constant buffer retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the constant buffer to override. |
| buffer | The buffer to bind. |
| offset | Offset from the start of the buffer in bytes. |
| size | Size in bytes of the area to bind. |

### Description

Add a command to bind a global constant buffer.

See [Shader.SetGlobalConstantBuffer](Shader.SetGlobalConstantBuffer.md) for usage.
