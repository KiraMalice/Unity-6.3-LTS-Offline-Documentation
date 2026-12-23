---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.ApplyRulesIfTagsEqualAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.ApplyRulesIfTagsEqualAttribute.html"
source_sha256: e7c4940975f83a0e9d040fa2094159c6a33c50095ffaf85bdeff6225493a4955
---

# ApplyRulesIfTagsEqualAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.TagConstraintAttribute](ShaderKeywordFilter.TagConstraintAttribute.md)

## Declaration

```csharp

```

### Description

Enable or disable shader keyword filter attributes based on shader tags.

If you use this attribute, Unity enables [filter attributes](ShaderKeywordFilter.FilterAttribute.md) if the shader compilation context contains matching tags.  
  
 The following example builds only variants including the `FeatureA` keyword, if the shader is a Universal Render Pipeline (URP) shader.

```csharp
using UnityEditor.ShaderKeywordFilter;

[ShaderKeywordFilter.ApplyRulesIfTagsEqual("RenderPipeline", "UniversalPipeline")]
[SelectIf(true, keywordNames: "FeatureA")]
bool forceFeatureA;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [ApplyRulesIfTagsEqualAttribute](ShaderKeywordFilter.ApplyRulesIfTagsEqualAttribute-ctor.md) | Enable or disable shader keyword filter attributes based on shader tags. |

### Inherited Members
