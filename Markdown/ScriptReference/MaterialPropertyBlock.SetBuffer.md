---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetBuffer.html"
source_sha256: 57ac9ebe5bf2ef93171da24e10c276512004fd058b9dc1e00f580e5a4225c6a2
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetBuffer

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
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| value | The [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) to set. |

### Description

Set a buffer property.

Adds a property to the block. If a buffer property with the given name already exists, the old value is replaced.  
  
Additional resources: [SetColor](MaterialPropertyBlock.SetColor.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetFloat](MaterialPropertyBlock.SetFloat.md), [SetTexture](MaterialPropertyBlock.SetTexture.md).
