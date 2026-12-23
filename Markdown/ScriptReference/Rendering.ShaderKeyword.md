---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderKeyword.html"
source_sha256: 7e9ae1ec069b6419fdeb908e1f4e0a30e8df098337cc77825f06fce80fca3db5
---

# ShaderKeyword

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents an identifier for a specific code path in a shader.

Unity now provides the [LocalKeyword](Rendering.LocalKeyword.md) and [GlobalKeyword](Rendering.GlobalKeyword.md) APIs which are more performant than ShaderKeyword. It is best practice to use these APIs instead.  
  
Additional resources: [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [ShaderKeywordSet](Rendering.ShaderKeywordSet.md), [Shader.EnableKeyword](Shader.EnableKeyword.md), [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [Declaring and using shader keywords in HLSL](../Manual/SL-MultipleProgramVariants.md).

### Properties

| Property | Description |
| --- | --- |
| [index](Rendering.ShaderKeyword-index.md) | The index of the shader keyword. |
| [name](Rendering.ShaderKeyword-name.md) | The name of the shader keyword. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [ShaderKeyword](Rendering.ShaderKeyword-ctor.md) | Initializes a new instance of the ShaderKeyword class from a shader global keyword name. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsValid](Rendering.ShaderKeyword.IsValid.md) | Checks whether the global shader keyword exists. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetGlobalKeywordType](Rendering.ShaderKeyword.GetGlobalKeywordType.md) | Returns the type of global keyword: built-in or user defined. |
| [IsKeywordLocal](Rendering.ShaderKeyword.IsKeywordLocal.md) | Returns true if the keyword is local. |
