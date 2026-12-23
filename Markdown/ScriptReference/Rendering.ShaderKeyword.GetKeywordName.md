---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderKeyword.GetKeywordName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderKeyword.GetKeywordName.html"
source_sha256: 510c495676ba5155aafb90f9a6368ce0a27e3a87511479627c7a434e87a0e5ac
---

**Removed**

# [ShaderKeyword](Rendering.ShaderKeyword.md).GetKeywordName

## Declaration

```csharp
Obsolete 


public static string GetKeywordName(Shader shader,
Rendering.ShaderKeyword index);
```

## Declaration

```csharp
Obsolete 


public static string GetKeywordName(ComputeShader shader,
Rendering.ShaderKeyword index);
```

## Declaration

```csharp
Obsolete 


public string GetKeywordName();
```

### Description

Gets the string name of the keyword.

Unity now provides the [ShaderKeyword.name](Rendering.ShaderKeyword-name.md) API which works with all shader keyword types. It is best practice to use this API instead.
