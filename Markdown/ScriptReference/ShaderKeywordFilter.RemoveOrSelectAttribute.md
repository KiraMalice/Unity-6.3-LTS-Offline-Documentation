---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.RemoveOrSelectAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.RemoveOrSelectAttribute.html"
source_sha256: 0b31835ac30c9a1443b01af2db388e1aa2a347c1f72c6d2e2f69b67fd21d6b46
---

# RemoveOrSelectAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.FilterAttribute](ShaderKeywordFilter.FilterAttribute.md)

## Declaration

```csharp

```

### Description

Either remove or include the specified shader keywords in the build, depending on the data field underneath.

Unity does the following in all `multi_compile` keyword sets:

- Removes `keywordNames` if the data field under `RemoveOrSelect` matches the value of `condition`.
- Includes only `keywordNames` if the data field under `RemoveOrSelect` does not match the value of `condition`.

```csharp
using UnityEditor.ShaderKeywordFilter;

[RemoveOrSelect(false, keywordNames: "FeatureA")]
bool hasFeatureA;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [RemoveOrSelectAttribute](ShaderKeywordFilter.RemoveOrSelectAttribute-ctor.md) | Either remove or include the specified shader keywords in the build, depending on the data field underneath. |

### Inherited Members
