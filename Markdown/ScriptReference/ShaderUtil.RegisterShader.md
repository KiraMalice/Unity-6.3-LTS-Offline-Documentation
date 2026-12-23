---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.RegisterShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.RegisterShader.html"
source_sha256: 7ed7aee417ff9fe8b5aaee61d2d2f102528f4d035fc1db99458ad9e8411dc5d1
---

# [ShaderUtil](ShaderUtil.md).RegisterShader

## Declaration

```csharp
public static void RegisterShader(Shader shader);
```

### Description

Register a user created shader.

Register a [Shader](Shader.md) created with ShaderUtil.CreateShaderAsset with Unity. This is required if you wish your shader to exist when calling [Shader.Find](Shader.Find.md) and the material inspector shader menu.
