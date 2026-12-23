---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.KeyEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.KeyEvent.html"
source_sha256: 521c852d99d5ee9fa9ac05eea872768959403c875467d41050410c5f71a170dd
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).KeyEvent

## Declaration

```csharp
protected void KeyEvent();
```

### Description

Override this method to handle events when the TreeView has keyboard focus.

The TreeView should not handle key events if it does not have keyboard focus therefore this method is only called when [GUIUtility.keyboardControl](GUIUtility-keyboardControl.md) == [treeViewControlID](IMGUI.Controls.TreeView_1-treeViewControlID.md).
