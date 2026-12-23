---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.RemoveIfNotAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.RemoveIfNotAttribute.html"
source_sha256: 2d2b9897f11b4c2e20c7ac3c1f5ccd05e6f74ddcf585590a987a57134d419108
---

# RemoveIfNotAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.FilterAttribute](ShaderKeywordFilter.FilterAttribute.md)

## Declaration

```csharp

```

### Description

Remove the specified shader keywords from the build if the data field doesn't match the condition.

If the data field under `RemoveIf` doesn't match the value of `condition`, Unity removes `keywordNames` in any `multi_compile` keyword set.

```csharp
using UnityEditor.ShaderKeywordFilter;

[RemoveIfNot(true, keywordNames: "FeatureA")]
bool enableFeatureA;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [RemoveIfNotAttribute](ShaderKeywordFilter.RemoveIfNotAttribute-ctor.md) | Remove the specified shader keywords from the build if the data field doesn't match the condition. |

### Inherited Members
