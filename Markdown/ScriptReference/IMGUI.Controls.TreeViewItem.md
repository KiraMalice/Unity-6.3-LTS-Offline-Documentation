---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeViewItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeViewItem.html"
source_sha256: b9955a2faf93356dc0d24001df8668024ac65a5b679944eef584b87990ff873b
---

**Method group is Obsolete**

# TreeViewItem

class in
UnityEditor.IMGUI.Controls

/

Inherits from:[IMGUI.Controls.TreeViewItem\_1](IMGUI.Controls.TreeViewItem_1.md)

## Declaration

```csharp
Obsolete
```

### Description

The TreeViewItem is used to build the tree representation of a tree data structure.

The TreeViewItem can be derived from to add custom data.  
  
Additional resources: [TreeView](UIElements.TreeView.md).

### Inherited Members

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

### Public Methods

| Method | Description |
| --- | --- |
| [AddChild](IMGUI.Controls.TreeViewItem_1.AddChild.md) | Helper method that adds the child TreeViewItem to the children list and sets the parent property on the child. |
