---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.GetAncestors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.GetAncestors.html"
source_sha256: 9adfadd9d5ab6ed6a42773921c319496025a0781998af08a804d139a4b6e6843
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).GetAncestors

## Declaration

```csharp
protected IList<TIdentifier> GetAncestors(TIdentifier id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | TreeViewItem ID. |

### Returns

**IList<TIdentifier>**
List of all the ancestors of a given item with ID id.

### Description

This method is e.g. used for revealing items that are currently under a collapsed item.

It is called automatically from TreeView methods such as RevealItem. If the full item tree have not been built in BuildRoot(), you should override this method to use your backend data to find the correct ancestors for the given item otherwise RevealItem will fail.  
  
Default behavior: The item with ID id is found by searching from the rootItem through all its descendants. Once found, its parent and its parent’s parent, etc. are collected as ancestors. This efault behavior assumes the full tree has been built.  
  
Additional resources: [GetDescendantsThatHaveChildren](IMGUI.Controls.TreeView_1.GetDescendantsThatHaveChildren.md).
