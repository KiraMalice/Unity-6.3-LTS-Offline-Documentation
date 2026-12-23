---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeViewItem_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeViewItem_1.html"
source_sha256: d9cdcb8f3a2272e7b9b0c8c3bee0ec13cd6eae1150145c44c2e5c0b3e67122bb
---

# TreeViewItem<T0>

class in
UnityEditor.IMGUI.Controls

## Declaration

```csharp

```

### Description

The TreeViewItem is used to build the tree representation of a tree data structure.

The TreeViewItem can be derived from to add custom data.  
  
Additional resources: [TreeView<T0>](IMGUI.Controls.TreeView_1.md).

### Properties

| Property | Description |
| --- | --- |
| [children](IMGUI.Controls.TreeViewItem_1-children.md) | The list of child items of this TreeViewItem. |
| [depth](IMGUI.Controls.TreeViewItem_1-depth.md) | The depth refers to how many ancestors this item has, and corresponds to the number of horizontal ‘indents’ this item has. |
| [displayName](IMGUI.Controls.TreeViewItem_1-displayName.md) | Name shown for this item when rendered. |
| [hasChildren](IMGUI.Controls.TreeViewItem_1-hasChildren.md) | Returns true if children has any items. |
| [icon](IMGUI.Controls.TreeViewItem_1-icon.md) | If set, this icon will be rendered to the left of the displayName. The icon is rendered at 16x16 points by default. |
| [id](IMGUI.Controls.TreeViewItem_1-id.md) | Unique ID for an item. |
| [parent](IMGUI.Controls.TreeViewItem_1-parent.md) | The parent of this TreeViewItem. If it is null then it is considered the root of the TreeViewItem tree. |

### Constructors

| Constructor | Description |
| --- | --- |
| [TreeViewItem\_1](IMGUI.Controls.TreeViewItem_1-ctor.md) | TreeViewItem constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddChild](IMGUI.Controls.TreeViewItem_1.AddChild.md) | Helper method that adds the child TreeViewItem to the children list and sets the parent property on the child. |
