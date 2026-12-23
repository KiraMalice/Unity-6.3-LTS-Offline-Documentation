---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetBuffer.html"
source_sha256: 88c37535fef8a95c350bce5ed22038160abe9cc6b67786685da896e19506cdb3
---

# [Material](Material.md).SetBuffer

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetBuffer(string name,
ComputeBuffer value);
```

## Declaration

```csharp
public void SetBuffer(int nameID,
ComputeBuffer value);
```

## Declaration

```csharp
public void SetBuffer(string name,
GraphicsBuffer value);
```

## Declaration

```csharp
public void SetBuffer(int nameID,
GraphicsBuffer value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name. |
| value | The [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) value to set. |

### Description

Sets a named buffer value.

Additional resources: [ComputeShader](ComputeShader.md), [ComputeBuffer](ComputeBuffer.md), [GraphicsBuffer](GraphicsBuffer.md).
