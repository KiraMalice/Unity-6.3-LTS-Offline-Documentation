---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.RemoveIfAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.RemoveIfAttribute.html"
source_sha256: 10bb47fc5c294a38d1980ea2866f11a1ab30b7f3d6fc9f3913d409f32dd7c8d1
---

# RemoveIfAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.FilterAttribute](ShaderKeywordFilter.FilterAttribute.md)

## Declaration

```csharp

```

### Description

Remove the specified shader keywords from the build if the data field matches the condition.

If the data field under `RemoveIf` matches the value of `condition`, Unity removes `keywordNames` in any `multi_compile` keyword set.

```csharp
using UnityEditor.ShaderKeywordFilter;

[RemoveIf(false, keywordNames: "FeatureA")]
bool enableFeatureA;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [RemoveIfAttribute](ShaderKeywordFilter.RemoveIfAttribute-ctor.md) | Remove the specified shader keywords from the build if the data field matches the condition. |

### Inherited Members
