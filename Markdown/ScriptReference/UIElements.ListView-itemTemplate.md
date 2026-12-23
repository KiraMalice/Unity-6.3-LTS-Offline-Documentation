---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ListView-itemTemplate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ListView-itemTemplate.html"
source_sha256: aaccbfd83f80f822f268f3ca634f6e9d42c5127d930591b67849141234a2b53c
---

# [ListView](UIElements.ListView.md).itemTemplate

## Declaration

```csharp
public UIElements.VisualTreeAsset itemTemplate;
```

### Description

A UXML template that constructs each recycled and rebound element within the list.
This template is designed to replace the makeItem definition.

You can use it along with [BaseListView.bindingSourceSelectionMode](UIElements.BaseListView-bindingSourceSelectionMode.md) and bindings to have a completely codeless workflow.
