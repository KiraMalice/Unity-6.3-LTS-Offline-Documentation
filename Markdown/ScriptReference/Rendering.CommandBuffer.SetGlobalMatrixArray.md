---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalMatrixArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalMatrixArray.html"
source_sha256: a579ffea383ccbb37c92aed94b4b0034f17a12e349fa52024ca952ddb09991d9
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalMatrixArray

## Declaration

```csharp
public void SetGlobalMatrixArray(string propertyName,
Matrix4x4[] values);
```

## Declaration

```csharp
public void SetGlobalMatrixArray(int nameID,
Matrix4x4[] values);
```

## Declaration

```csharp
public void SetGlobalMatrixArray(string propertyName,
List<Matrix4x4> values);
```

## Declaration

```csharp
public void SetGlobalMatrixArray(int nameID,
List<Matrix4x4> values);
```

### Description

Add a "set global shader matrix array property" command.

When the command buffer will be executed, a global shader matrix array property will be set at this point. The effect is as if [Shader.SetGlobalMatrixArray](Shader.SetGlobalMatrixArray.md) was called.
