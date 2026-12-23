---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalColor.html"
source_sha256: a0580896e7abed64434fa4f0c4f9c5e169481da331437451b309e1d78b21c266
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalColor

## Declaration

```csharp
public void SetGlobalColor(string name,
Color value);
```

## Declaration

```csharp
public void SetGlobalColor(int nameID,
Color value);
```

### Description

Add a "set global shader color property" command.

When the command buffer will be executed, a global shader color property will be set at this point. The effect is as if [Shader.SetGlobalColor](Shader.SetGlobalColor.md) was called.
