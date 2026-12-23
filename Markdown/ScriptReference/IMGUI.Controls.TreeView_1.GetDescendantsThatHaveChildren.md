---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.GetDescendantsThatHaveChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.GetDescendantsThatHaveChildren.html"
source_sha256: 5eb24872f4f8e9b9afa21b466531a7a76ad47395236f65920aa9b1b417955755
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).GetDescendantsThatHaveChildren

## Declaration

```csharp
protected IList<TIdentifier> GetDescendantsThatHaveChildren(TIdentifier id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | TreeViewItem ID. |

### Returns

**IList<TIdentifier>**
Descendants that have children.

### Description

Returns all descendants for the item with ID id that have children.

It is used for expanding entire sub-trees. It is called automatically from some TreeView methods. If the full item tree has not been built in BuildRoot(), then override this method and use your back-end data to find the correct descendants for the given item.   
  
  
Default behavior: The item with ID id is found by searching from the rootItem through all its descendants. Once found, all its descendants that have children are collected. Assumes the full tree has been built.  
  
Additional resources: [GetAncestors](IMGUI.Controls.TreeView_1.GetAncestors.md).
