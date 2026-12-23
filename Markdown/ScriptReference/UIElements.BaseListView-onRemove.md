---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-onRemove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-onRemove.html"
source_sha256: ffcb9a3fab49d7e9a5e52dec2031cae553b004e019fa0b38233313611472406f
---

# [BaseListView](UIElements.BaseListView.md).onRemove

## Declaration

```csharp
public Action<BaseListView> onRemove;
```

### Description

This callback allows the user to implement their own code to be executed when the Remove Button is clicked.

This callback will only be called if showAddRemoveFooter is set to `true`.
Setting this callback to anything other than `null` will override the basic remove behavior.
