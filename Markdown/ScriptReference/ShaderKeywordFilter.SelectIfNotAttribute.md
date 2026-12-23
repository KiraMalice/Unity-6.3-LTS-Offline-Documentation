---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.SelectIfNotAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.SelectIfNotAttribute.html"
source_sha256: 854294840630be3c4df78c3a453348cd39e2b0bec0726f134f4582017fecdb34
---

# SelectIfNotAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.FilterAttribute](ShaderKeywordFilter.FilterAttribute.md)

## Declaration

```csharp

```

### Description

Include only the specified shader keywords in the build if the data field doesn't match the condition.

If the data field under `SelectIf` doesn't match the value of `condition`, Unity includes only `keywordNames` in any `multi_compile` keyword set.

```csharp
using UnityEditor.ShaderKeywordFilter;

[SelectIfNot(false, keywordNames: "FeatureA")]
bool forceFeatureA;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [SelectIfNotAttribute](ShaderKeywordFilter.SelectIfNotAttribute-ctor.md) | Include only the specified shader keywords in the build if the data field doesn't match the condition. |

### Inherited Members
