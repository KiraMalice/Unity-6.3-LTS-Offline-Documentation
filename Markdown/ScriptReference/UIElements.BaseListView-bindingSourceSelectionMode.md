---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-bindingSourceSelectionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-bindingSourceSelectionMode.html"
source_sha256: bbd03168d1c229e77e622eab515e9277f019f93af8196bbf9fbc6ec4004036c1
---

# [BaseListView](UIElements.BaseListView.md).bindingSourceSelectionMode

## Declaration

```csharp
public UIElements.BindingSourceSelectionMode bindingSourceSelectionMode;
```

### Description

This property controls whether every element in the list will get its data source setup automatically to the
correct item in the collection's source.

When set to `AutoAssign`, the bind callbacks don't need to be specified, since bindings can be used
to fill the elements.
