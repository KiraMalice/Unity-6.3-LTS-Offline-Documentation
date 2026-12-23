---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetConstantBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetConstantBuffer.html"
source_sha256: 1d9319bf48511cb21b41aacdd685e53ecf732c78ef4b799241e19822b9acfd2c
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetConstantBuffer

## Declaration

```csharp
public void SetConstantBuffer(string name,
ComputeBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(int nameID,
ComputeBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(string name,
GraphicsBuffer value,
int offset,
int size);
```

## Declaration

```csharp
public void SetConstantBuffer(int nameID,
GraphicsBuffer value,
int offset,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the constant buffer to override. |
| value | The buffer to override the constant buffer values with. |
| offset | Offset in bytes from the beginning of the buffer to bind. Must be a multiple of [SystemInfo.constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md), or 0 if that value is 0. |
| size | The number of bytes to bind. |
| nameID | The shader property ID of the constant buffer to override. |

### Description

Sets a [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md) as a named constant buffer for the MaterialPropertyBlock.

Additional resources: [Material.SetConstantBuffer](Material.SetConstantBuffer.md).
