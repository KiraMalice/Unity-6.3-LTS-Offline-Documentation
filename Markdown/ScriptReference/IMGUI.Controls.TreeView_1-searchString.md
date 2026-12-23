---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1-searchString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1-searchString.html"
source_sha256: 8b7c4c9115d2bc7f92885aa55374bba9cdf9f027a827fd47c84381fd6e037242
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).searchString

## Declaration

```csharp
public string searchString;
```

### Description

Current search string of the TreeView.

If this search string is set then remember to use it to filter items when [BuildRows](IMGUI.Controls.TreeView_1.BuildRows.md) is called. Note that this search string is stored in the TreeViewState object ([state](IMGUI.Controls.TreeView_1-state.md)).
