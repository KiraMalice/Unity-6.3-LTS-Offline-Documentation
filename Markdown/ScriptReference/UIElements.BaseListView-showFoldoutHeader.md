---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-showFoldoutHeader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-showFoldoutHeader.html"
source_sha256: 459c0207cd7353af956e699798afd09413ea1895b6df5130e52b8dc726c51e83
---

# [BaseListView](UIElements.BaseListView.md).showFoldoutHeader

## Declaration

```csharp
public bool showFoldoutHeader;
```

### Description

This property controls whether the list view displays a header, in the form of a foldout that can be expanded or collapsed.

The default value is `false`.
When this property is set to `true`, Unity adds a foldout in the hierarchy of the list view and moves
the scroll view inside that newly created foldout. You can change the text of this foldout with headerTitle
property on the ListView.
If showBoundCollectionSize is set to `true`, the ListView includes a TextField to control
the array size.
If the makeHeader callback is set, no Foldout is shown.
