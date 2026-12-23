---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.HasShaderDefine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.HasShaderDefine.html"
source_sha256: 1ff27370050540626a3d9cef109fa55b99576b03a462f6b0a76bc336db4309db
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).HasShaderDefine

## Declaration

```csharp
public static bool HasShaderDefine(Rendering.GraphicsTier tier,
Rendering.BuiltinShaderDefine defineHash);
```

### Description

Returns true if shader define was set when compiling shaders for current [GraphicsTier](Rendering.GraphicsTier.md). Graphics Tiers are only available in the Built-in Render Pipeline.

---

## Declaration

```csharp
public static bool HasShaderDefine(Rendering.BuiltinShaderDefine defineHash);
```

### Description

Returns true if shader define was set when compiling shaders for a given [GraphicsTier](Rendering.GraphicsTier.md). Graphics Tiers are only available in the Built-in Render Pipeline.
