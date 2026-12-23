---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.SearchTreeEntry-level.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.SearchTreeEntry-level.html"
source_sha256: 5a018096ecb2fb67ddf7b8f44187ef5d53d46df43bd959efe3086b7ac462e8a9
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [SearchTreeEntry](Experimental.GraphView.SearchTreeEntry.md).level

## Declaration

```csharp
public int level;
```

### Description

The level of the entry in the search tree.

The search entry is automatically parented by the SearchTreeGroupEntry at the previous, lower level.
If the level is set to zero, the search entry appears at the root.
