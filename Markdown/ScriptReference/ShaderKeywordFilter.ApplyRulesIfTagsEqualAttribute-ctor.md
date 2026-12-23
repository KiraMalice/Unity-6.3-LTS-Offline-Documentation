---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.ApplyRulesIfTagsEqualAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.ApplyRulesIfTagsEqualAttribute-ctor.html"
source_sha256: cca2716441c7d52373ab05afc9d77315b0def1f6d5ae1a3555f2f80b8d091c5f
---

# ApplyRulesIfTagsEqualAttribute Constructor

## Declaration

```csharp
public ApplyRulesIfTagsEqualAttribute(params string[] tags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tags | An array of strings with tag names and values. Use the first element in the array for the tag name, then the second element for the tag value, and so on. |

### Description

Enable or disable shader keyword filter attributes based on shader tags.

Unity enables filter attributes if the shader compilation context contains any of the tags.
