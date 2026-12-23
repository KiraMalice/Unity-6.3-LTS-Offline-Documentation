---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.SelectIfAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.SelectIfAttribute.html"
source_sha256: 248a8da8c78879e76765ddd5d7762b79d6f4e1060f0130f5d3ab20500fc9bc49
---

# SelectIfAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.FilterAttribute](ShaderKeywordFilter.FilterAttribute.md)

## Declaration

```csharp

```

### Description

Include only the specified shader keywords in the build if the data field matches the condition.

If the data field under `SelectIf` matches the value of `condition`, Unity includes only `keywordNames` in any `multi_compile` keyword set.

```csharp
using UnityEditor.ShaderKeywordFilter;

[SelectIf(true, keywordNames: "FeatureA")]
bool forceFeatureA;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [SelectIfAttribute](ShaderKeywordFilter.SelectIfAttribute-ctor.md) | Include only the specified shader keywords in the build if the data field matches the condition. |

### Inherited Members
