---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalBuffer.html"
source_sha256: 8cac53a5fa5c8c2add954c9d0aaf4520d2c94c48f39c20baace85e0190ad4112
---

# [Shader](Shader.md).SetGlobalBuffer

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalBuffer(string name,
ComputeBuffer value);
```

## Declaration

```csharp
public static void SetGlobalBuffer(int nameID,
ComputeBuffer value);
```

## Declaration

```csharp
public static void SetGlobalBuffer(string name,
GraphicsBuffer value);
```

## Declaration

```csharp
public static void SetGlobalBuffer(int nameID,
GraphicsBuffer value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |
| value | The buffer to set. |

### Description

Sets a global buffer property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Additional resources: [SetGlobalTexture](Shader.SetGlobalTexture.md), [ComputeBuffer](ComputeBuffer.md) class, [GraphicsBuffer](GraphicsBuffer.md) class, [ShaderLab documentation](../Manual/Shaders.md).
