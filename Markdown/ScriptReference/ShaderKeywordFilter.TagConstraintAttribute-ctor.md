---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.TagConstraintAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.TagConstraintAttribute-ctor.html"
source_sha256: a40f0fc67ab1141d89c0fb557302eba6606bd885365971bcd08cf2719c5d6afa
---

# TagConstraintAttribute Constructor

## Declaration

```csharp
public TagConstraintAttribute(bool negate,
params string[] tags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| negate | Set to `true` to enable filter attributes when shader tags do not match any of the `tags`. |
| tags | The array of tag name-value pairs to match to. |

### Description

Enable or disable shader keyword filter attributes based on shader tags.

Unity enables filter attributes if the shader compilation context contains any of the tags.
