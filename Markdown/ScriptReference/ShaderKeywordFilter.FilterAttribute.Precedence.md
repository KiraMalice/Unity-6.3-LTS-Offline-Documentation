---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.FilterAttribute.Precedence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.FilterAttribute.Precedence.html"
source_sha256: d2bed794dac2302e0233a1f3533fed3330b003307cc5cc4d70028ed570eb8c3b
---

# Precedence

enumeration

## Declaration

```csharp

```

### Description

The precedence rules of shader keyword filter attributes that are active on the same keywords.

### Properties

| Property | Description |
| --- | --- |
| [Normal](ShaderKeywordFilter.FilterAttribute.Precedence.Normal.md) | Unity ignores the shader keyword filter attribute if there's already an active attribute for the same keywords. |
| [Override](ShaderKeywordFilter.FilterAttribute.Precedence.Override.md) | Unity overrides any already active attributes on the same keywords with this shader keyword filter attribute. |
