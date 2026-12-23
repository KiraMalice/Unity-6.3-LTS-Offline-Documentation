---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-onAdd.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-onAdd.html"
source_sha256: f2b3510a12c84817c9c4ebb0598a47d3221783a57ef121fa4e6d358db9091d33
---

# [BaseListView](UIElements.BaseListView.md).onAdd

## Declaration

```csharp
public Action<BaseListView> onAdd;
```

### Description

This callback allows the user to implement their own code to be executed when the Add Button is clicked.

This callback will only be called if showAddRemoveFooter is set to `true`.
Setting this callback to anything other than `null` will override the basic add behavior.
This callback will be overriden if the overridingAddButtonBehavior callback is set.
