---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISelectorEngine.SelectObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISelectorEngine.SelectObject.html"
source_sha256: eac6dd36cc7378b54dda706d52c7ffa1a26b28fb8c9ab36aa1f2c4bd1be39476
---

# [ISelectorEngine](SearchService.ISelectorEngine.md).SelectObject

## Declaration

```csharp
public bool SelectObject(SearchService.ISearchContext context,
Action<Object,bool> onObjectSelectorClosed,
Action<Object> onObjectSelectedUpdated);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The search context. |
| onObjectSelectorClosed | Callback to call when the selector window is closed. The callback takes two arguments. The first argument is the selected object, or null for none. The second is a boolean that indicates whether the operation was cancelled or not. |
| onObjectSelectedUpdated | Callback to call when the selection in the window changes. This callback takes one argument: the selected object, or null for none. |

### Returns

**bool**
True if the search engine handles the object select operation, false otherwise. If false is returned, the default object selector is used instead.

### Description

This function is called when a window must be opened to perform a search and select operation.

If the function returns false, the default selector is used instead.
