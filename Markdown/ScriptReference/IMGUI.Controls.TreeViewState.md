---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeViewState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeViewState.html"
source_sha256: a1164d610d91e933a2693d4b1baaa63263ad239f26545734d66f679ec6d5fe08
---

**Method group is Obsolete**

# TreeViewState

class in
UnityEditor.IMGUI.Controls

/

Inherits from:[IMGUI.Controls.TreeViewState\_1](IMGUI.Controls.TreeViewState_1.md)

## Declaration

```csharp
Obsolete
```

### Description

The TreeViewState contains serializable state information for the TreeView.

This is primarily state that the user could have changed by interacting with the TreeView, for example the selection state, expanded state, navigation state and scroll state.  
  
The TreeViewState is the only state that should be serialized/deserialized in the TreeView. The TreeView itself is not serializable and should be reconstructed from the tree data it is representing.  
  
All the state contained in this class is updated by the TreeView itself. Access to this state can also be done through the TreeView API.

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [expandedIDs](IMGUI.Controls.TreeViewState_1-expandedIDs.md) | This is the list of currently expanded TreeViewItem IDs. |
| [lastClickedID](IMGUI.Controls.TreeViewState_1-lastClickedID.md) | The ID for the TreeViewItem that currently is being used for multi selection and key navigation. |
| [scrollPos](IMGUI.Controls.TreeViewState_1-scrollPos.md) | The current scroll values of the TreeView's scroll view. |
| [searchString](IMGUI.Controls.TreeViewState_1-searchString.md) | Search string state that can be used in the TreeView to filter the tree data when creating the TreeViewItems. |
| [selectedIDs](IMGUI.Controls.TreeViewState_1-selectedIDs.md) | Selected TreeViewItem IDs. Use of the SetSelection and IsSelected API will access this state. |
