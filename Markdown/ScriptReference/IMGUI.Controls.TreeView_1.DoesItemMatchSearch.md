---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.DoesItemMatchSearch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.DoesItemMatchSearch.html"
source_sha256: 45e7eb3d6e00e81702d5bdcafa04d46416883136719e3d026b3d3da3d0904011
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).DoesItemMatchSearch

## Declaration

```csharp
protected bool DoesItemMatchSearch(TreeViewItem<TIdentifier> item,
string search);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Item used for matching against the search string. |
| search | The search string of the TreeView. |

### Returns

**bool**
True if item matches search string, otherwise false.

### Description

Override this function to extend or change the search behavior.

This function is called automatically for each TreeViewItem by the default BuildRows method. If true is returned then the TreeViewItem becomes part of the search result.  
  
If you are overriding BuildRows and are building only the visible rows then handle the search yourself against your backend which has all the state.  
  
By default this function is matching the search string against the name of the item.
