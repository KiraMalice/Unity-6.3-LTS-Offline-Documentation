---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalVectorArray.html"
source_sha256: 466907dd5458f4f6b68b64c3dfea6c44b3840d8b0a0717816a71bdf0f827a32a
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalVectorArray

## Declaration

```csharp
public void SetGlobalVectorArray(string propertyName,
Vector4[] values);
```

## Declaration

```csharp
public void SetGlobalVectorArray(int nameID,
Vector4[] values);
```

## Declaration

```csharp
public void SetGlobalVectorArray(string propertyName,
List<Vector4> values);
```

## Declaration

```csharp
public void SetGlobalVectorArray(int nameID,
List<Vector4> values);
```

### Description

Add a "set global shader vector array property" command.

When the command buffer will be executed, a global shader vector array property will be set at this point. The effect is as if [Shader.SetGlobalVectorArray](Shader.SetGlobalVectorArray.md) was called.
