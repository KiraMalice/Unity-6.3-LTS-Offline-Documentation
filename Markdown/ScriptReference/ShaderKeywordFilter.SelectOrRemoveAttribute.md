---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.SelectOrRemoveAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.SelectOrRemoveAttribute.html"
source_sha256: c226efe65d1a77782dafacdd6ac209b73043840c8f8e11c2d59d5cecda887cc7
---

# SelectOrRemoveAttribute

class in
UnityEditor.ShaderKeywordFilter

/

Inherits from:[ShaderKeywordFilter.FilterAttribute](ShaderKeywordFilter.FilterAttribute.md)

## Declaration

```csharp

```

### Description

Either include or remove the specified shader keywords in the build, depending on the data field underneath.

Unity does the following in all `multi_compile` keyword sets:

- Includes only `keywordNames` if the data field under `SelectOrRemove` matches the value of `condition`.
- Removes `keywordNames` if the data field under `SelectOrRemove` does not match the value of `condition`.

```csharp
using UnityEditor.ShaderKeywordFilter;

[SelectOrRemove(true, keywordNames: "FeatureA")]
bool hasFeatureA;
```

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [SelectOrRemoveAttribute](ShaderKeywordFilter.SelectOrRemoveAttribute-ctor.md) | Either include or remove the specified shader keywords in the build, depending on the data field underneath. |

### Inherited Members
