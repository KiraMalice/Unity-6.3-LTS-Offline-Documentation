---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.FilterAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.FilterAction.html"
source_sha256: c8e3f85134f0bf0e49eba5d4081a9eb89427510e446c86afe2cc96ef5ede8d53
---

# FilterAction

enumeration

## Declaration

```csharp

```

### Description

Whether shader keyword filter attributes include the keywords, remove the keywords or do nothing, based on the attribute condition evaluation.

### Properties

| Property | Description |
| --- | --- |
| [Select](ShaderKeywordFilter.FilterAction.Select.md) | Includes only the keywords in any multi\_compile keyword set containing them, if the attribute condition evaluates as true. |
| [Remove](ShaderKeywordFilter.FilterAction.Remove.md) | Removes the keywords from any multi\_compile keyword set containing them, if the attribute condition evaluates as true. |
| [SelectOrRemove](ShaderKeywordFilter.FilterAction.SelectOrRemove.md) | Includes only the keywords if the attribute condition evaluates as true. Removes the keywords if the attribute condition evaluates as false. |
