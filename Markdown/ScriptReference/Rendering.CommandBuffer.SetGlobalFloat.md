---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalFloat.html"
source_sha256: 51e5927bc77df3e23ef77da0e7a5b3d5be1cda516c7ed72ee279c0e13fbed562
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalFloat

## Declaration

```csharp
public void SetGlobalFloat(string name,
float value);
```

## Declaration

```csharp
public void SetGlobalFloat(int nameID,
float value);
```

### Description

Add a "set global shader float property" command.

When the command buffer will be executed, a global shader float property will be set at this point. The effect is as if [Shader.SetGlobalFloat](Shader.SetGlobalFloat.md) was called.
