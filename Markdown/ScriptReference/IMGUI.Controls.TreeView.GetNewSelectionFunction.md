---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.GetNewSelectionFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.GetNewSelectionFunction.html"
source_sha256: 5ea6409b601864782bafba52fb1044d2cf9ed62d796f45617d1440480593aba9
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).GetNewSelectionFunction

## Declaration

```csharp
Obsolete 


public delegate List<int> GetNewSelectionFunction(TreeViewItem clickedItem,
bool keepMultiSelection,
bool useActionKeyAsShift);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clickedItem | The item clicked, or selected via keyboard. |
| keepMultiSelection | Should existing selection be kept? This is used to support dragging or right-clicking one item in a multi-selection. |
| useShiftAsActionKey | Should the action key be treated like the shift key? If so, the action key also indicates a range selection. |

### Description

A callback which determines how TreeView handles selection changes in response to keys and mouse clicks.

Additional resources: [getNewSelectionOverride](UIElements.TreeView-getNewSelectionOverride.md).
