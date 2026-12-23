---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalFloatArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalFloatArray.html"
source_sha256: 32fb89c652c050736e997064517e02e5f6238652dd1223c46a409403f23c839f
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalFloatArray

## Declaration

```csharp
public void SetGlobalFloatArray(string propertyName,
float[] values);
```

## Declaration

```csharp
public void SetGlobalFloatArray(int nameID,
float[] values);
```

## Declaration

```csharp
public void SetGlobalFloatArray(string propertyName,
List<float> values);
```

## Declaration

```csharp
public void SetGlobalFloatArray(int nameID,
List<float> values);
```

### Description

Add a "set global shader float array property" command.

When the command buffer will be executed, a global shader float array property will be set at this point. The effect is as if [Shader.SetGlobalFloatArray](Shader.SetGlobalFloatArray.md) was called.
