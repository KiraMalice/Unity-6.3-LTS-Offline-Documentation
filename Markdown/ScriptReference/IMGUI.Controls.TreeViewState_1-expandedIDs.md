---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeViewState_1-expandedIDs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeViewState_1-expandedIDs.html"
source_sha256: fdd398a6c290e3666aa8a54a2604c0ce0ef98f238c61a12f989c747904436ab0
---

# [TreeViewState<T0>](IMGUI.Controls.TreeViewState_1.md).expandedIDs

## Declaration

```csharp
public List<TIdentifier> expandedIDs;
```

### Description

This is the list of currently expanded TreeViewItem IDs.

This state is maintained by the TreeView when the user interacts with the TreeView and when using the API. The TreeView assumes the list is sorted. So if setting this directly ensure to to sort the list afterwards: expandedIDs.Sort(); It is recommended to use the [TreeView<T0>.SetExpanded](IMGUI.Controls.TreeView_1.SetExpanded.md) instead which automatically handles this.
