---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DetailPrototype-useInstancing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DetailPrototype-useInstancing.html"
source_sha256: 8dde57e8ea5dd0ec741357e6f164b8b01ce51460737237688bbec36ba56ae6d7
---

# [DetailPrototype](DetailPrototype.md).useInstancing

## Declaration

```csharp
public bool useInstancing;
```

### Description

Indicates whether this detail prototype uses  [GPU Instancing](../Manual/GPUInstancing.md) for rendering.

When you set this value to `true`, Unity uses the Material and Shader used by the [prototype](DetailPrototype-prototype.md) GameObject for rendering.  
  
Currently this setting is only effective when you specify [DetailRenderMode.VertexLit](DetailRenderMode.VertexLit.md) as the [renderMode](DetailPrototype-renderMode.md).
