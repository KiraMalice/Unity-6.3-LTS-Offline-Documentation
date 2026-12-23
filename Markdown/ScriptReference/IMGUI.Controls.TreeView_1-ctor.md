---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1-ctor.html"
source_sha256: 1bf5e596ef18c9d0bf4f21ab6e00ccd7e33d3b13d6b00ef3e7a32ede8d39f24f
---

# TreeView<T0> Constructor

## Declaration

```csharp
public TreeView<T0>(TreeViewState<TIdentifier> state);
```

## Declaration

```csharp
public TreeView<T0>(TreeViewState<TIdentifier> state,
IMGUI.Controls.MultiColumnHeader multiColumnHeader);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | TreeView state (expanded items, selection etc.) |
| multiColumnHeader | Multi-column header for the TreeView. |

### Description

The TreeView is always constructed with a state object and optionally a multi-column header object if a header is needed.

Additional resources: [TreeViewState<T0>](IMGUI.Controls.TreeViewState_1.md), [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).
