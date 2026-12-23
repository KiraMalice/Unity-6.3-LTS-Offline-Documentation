---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.ISearchWindowProvider.CreateSearchTree.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.ISearchWindowProvider.CreateSearchTree.html"
source_sha256: 4e69063dcd57a53df8bedb94d937d1cce3c18bbb6d3c262d45d0ecff98f444fb
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ISearchWindowProvider](Experimental.GraphView.ISearchWindowProvider.md).CreateSearchTree

## Declaration

```csharp
public List<SearchTreeEntry> CreateSearchTree(Experimental.GraphView.SearchWindowContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Contextual data initially passed the window when first created. |

### Returns

**List<SearchTreeEntry>**
Returns the list of SearchTreeEntry objects displayed in the search window.

### Description

Generates data to populate the search window.

This method is invoked when the SearchWindow first opens and when it is reloaded. A reload occurs when entering playmode or when a scripting domain reloads.
The list of objects returned is not modified during reloading. It is therefore safe to reuse the list in each call to cache the list.
