---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-showAddRemoveFooter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-showAddRemoveFooter.html"
source_sha256: a50e6b259a51b39eb3d0776d08a9da6bd3d7bd14a9f13baae14dcfe98ae5c65b
---

# [BaseListView](UIElements.BaseListView.md).showAddRemoveFooter

## Declaration

```csharp
public bool showAddRemoveFooter;
```

### Description

This property controls whether a footer will be added to the list view.

The default value is `false`.
When this property is set to `true`, Unity adds a footer under the scroll view.
This footer contains two buttons:
A "+" button. When clicked, it adds a single item at the end of the list view.
A "-" button. When clicked, it removes all selected items, or the last item if none are selected.
If the makeFooter callback is set, it will override this property.
