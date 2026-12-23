---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView-state.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView-state.html"
source_sha256: b1abed936629ab661d3a4a64cd29c46618f8f1af0f458512d0420824070118b0
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).state

## Declaration

```csharp
Obsolete 

public TreeViewState state;
```

### Description

The state of the TreeView (expanded state, selection, scroll etc.)

The TreeViewState contains state information that the user could have changed, for example the selection state, expanded state, and scroll state. The TreeViewState is the only state that should be serialized/deserialized in the TreeView. This object is passed in when creating the TreeView and it is up to the client of the TreeView to decide how it should be persisted. For Editor windows it will usually be a serialized field in the window. The TreeView changes the state in this object when the user interacts with the TreeView.
