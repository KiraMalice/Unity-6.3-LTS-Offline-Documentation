---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.ApplyRulesIfTagsNotEqualAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.ApplyRulesIfTagsNotEqualAttribute-ctor.html"
source_sha256: 07ad732a0c8482c235f587f8175566cb90ae9d9edd08f68d92ab8589a7b8edd4
---

# ApplyRulesIfTagsNotEqualAttribute Constructor

## Declaration

```csharp
public ApplyRulesIfTagsNotEqualAttribute(params string[] tags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tags | An array of strings with tag names and values. Use the first element in the array for the tag name, then the second element for the tag value, and so on. |

### Description

Enable or disable shader keyword filter attributes based on shader tags.

Unity enables filter attributes if the shader compilation context does not contain any of the tags.
