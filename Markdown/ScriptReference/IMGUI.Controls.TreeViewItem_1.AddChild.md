---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeViewItem_1.AddChild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeViewItem_1.AddChild.html"
source_sha256: 8c2f402074b7f4b64c9ac409a57fe232562b1c6de73f5d2dc1ff4f4f50e3c3cd
---

# [TreeViewItem<T0>](IMGUI.Controls.TreeViewItem_1.md).AddChild

## Declaration

```csharp
public void AddChild(TreeViewItem<TIdentifier> child);
```

### Parameters

| Parameter | Description |
| --- | --- |
| child | TreeViewItem to be added to the children list. |

### Description

Helper method that adds the `child` TreeViewItem to the [children](IMGUI.Controls.TreeViewItem_1-children.md) list and sets the parent property on the `child`.
