---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalMatrix.html"
source_sha256: c698bf0181461506a9ff5280c3d411ecc2f2a9226a9b3369911c3531ba32c686
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalMatrix

## Declaration

```csharp
public void SetGlobalMatrix(string name,
Matrix4x4 value);
```

## Declaration

```csharp
public void SetGlobalMatrix(int nameID,
Matrix4x4 value);
```

### Description

Add a "set global shader matrix property" command.

When the command buffer will be executed, a global shader matrix property will be set at this point. The effect is as if [Shader.SetGlobalMatrix](Shader.SetGlobalMatrix.md) was called.
