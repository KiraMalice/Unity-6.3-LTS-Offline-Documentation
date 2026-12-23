---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.ApplyRulesIfNotGraphicsAPIAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.ApplyRulesIfNotGraphicsAPIAttribute.html"
source_sha256: ee6bc74af1e5096d4cbfd4ccd934ce3f9e71d71adf825923a4ac4e497d696d13
---

# ApplyRulesIfNotGraphicsAPIAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.GraphicsAPIConstraintAttribute](ShaderKeywordFilter.GraphicsAPIConstraintAttribute.md)

## Declaration

```csharp

```

### Description

Enable or disable shader keyword filter attributes based on the graphics API.

If you use this attribute, Unity enables [filter attributes](ShaderKeywordFilter.FilterAttribute.md) if the current build target doesn't match any of the `graphicsDeviceTypes`.  
  
 The following example builds only variants including the `FeatureA` keyword if you build for non-OpenGL graphics APIs.

```csharp
using UnityEditor.ShaderKeywordFilter;

[ApplyRulesIfNotGraphicsAPI(GraphicsDeviceType.OpenGLES3, GraphicsDeviceType.OpenGLCore)]
[SelectIf(true, keywordNames: "FeatureA")]
bool forceFeatureA;
```

### Constructors

| Constructor | Description |
| --- | --- |
| [ApplyRulesIfNotGraphicsAPIAttribute](ShaderKeywordFilter.ApplyRulesIfNotGraphicsAPIAttribute-ctor.md) | Enable or disable shader keyword filter attributes based on the graphics API. |

### Inherited Members
