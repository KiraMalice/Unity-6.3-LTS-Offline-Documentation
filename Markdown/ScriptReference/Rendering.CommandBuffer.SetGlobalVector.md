---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalVector.html"
source_sha256: 599748e0db0950acf6afe99a831bea84a0b0e2a68f71d55edc6d190388c2d422
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalVector

## Declaration

```csharp
public void SetGlobalVector(string name,
Vector4 value);
```

## Declaration

```csharp
public void SetGlobalVector(int nameID,
Vector4 value);
```

### Description

Add a "set global shader vector property" command.

When the command buffer will be executed, a global shader vector property will be set at this point. The effect is as if [Shader.SetGlobalVector](Shader.SetGlobalVector.md) was called.
