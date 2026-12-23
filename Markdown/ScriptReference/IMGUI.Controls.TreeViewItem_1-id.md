---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeViewItem_1-id.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeViewItem_1-id.html"
source_sha256: 1afcac2c42bafa0d35d71a57f9d0526778f9110c8e78724c4333f872f9e753ad
---

# [TreeViewItem<T0>](IMGUI.Controls.TreeViewItem_1.md).id

## Declaration

```csharp
public TIdentifier id;
```

### Description

Unique ID for an item.

This ID needs to be unique among all TreeViewItems and is used to identify a TreeViewItem.  
  
If the tree is representing objects derived from UnityEngine.Object, it is a good idea to use the ID returned from GetInstanceID() for each object as the ID, as these are guaranteed to be unique.
