---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.ApplyRulesIfTagsNotEqualAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.ApplyRulesIfTagsNotEqualAttribute.html"
source_sha256: 557d960b669ba1303d57cee30d4975ead26db256e244defa08c0dec0f9e5c2ca
---

# ApplyRulesIfTagsNotEqualAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.TagConstraintAttribute](ShaderKeywordFilter.TagConstraintAttribute.md)

## Declaration

```csharp

```

### Description

Enable or disable shader keyword filter attributes based on shader tags.

If you use this attribute, Unity enables [filter attributes](ShaderKeywordFilter.FilterAttribute.md) if the shader compilation context does not contain matching tags.  
  
 The following example builds only variants including the `FeatureA` keyword, if the shader is not a Universal Render Pipeline (URP) shader.

```csharp
using UnityEditor.ShaderKeywordFilter;

[ShaderKeywordFilter.ApplyRulesIfTagsNotEqual("RenderPipeline", "UniversalPipeline")]
[SelectIf(true, keywordNames: "FeatureA")]
bool forceFeatureA;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [ApplyRulesIfTagsNotEqualAttribute](ShaderKeywordFilter.ApplyRulesIfTagsNotEqualAttribute-ctor.md) | Enable or disable shader keyword filter attributes based on shader tags. |

### Inherited Members
