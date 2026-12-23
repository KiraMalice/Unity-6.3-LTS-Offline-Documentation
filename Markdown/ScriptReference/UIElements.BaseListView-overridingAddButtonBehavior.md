---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-overridingAddButtonBehavior.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-overridingAddButtonBehavior.html"
source_sha256: 877659907b4907f15b02baf07ae3ab27c4f4148d7f70ff5ee9c68994a815514a
---

# [BaseListView](UIElements.BaseListView.md).overridingAddButtonBehavior

## Declaration

```csharp
public Action<BaseListView,Button> overridingAddButtonBehavior;
```

### Description

This callback allows the user to implement a [DropdownMenu](UIElements.DropdownMenu.md) when the Add Button is clicked.

This callback will only be called if showAddRemoveFooter is set to `true`.
Setting this callback to anything other than `null` will override the basic add behavior.
This callback will override the onAdd callback.
