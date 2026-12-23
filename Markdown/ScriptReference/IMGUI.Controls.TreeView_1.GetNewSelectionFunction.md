---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.GetNewSelectionFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.GetNewSelectionFunction.html"
source_sha256: 5c8f9eaa7d1e9e3a055d5d3fd57a6cd57838be01e502744a4ba2038c2641a90e
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).GetNewSelectionFunction

## Declaration

```csharp
public delegate List<TIdentifier> GetNewSelectionFunction(TreeViewItem<TIdentifier> clickedItem,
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

Additional resources: [getNewSelectionOverride](IMGUI.Controls.TreeView_1-getNewSelectionOverride.md).
