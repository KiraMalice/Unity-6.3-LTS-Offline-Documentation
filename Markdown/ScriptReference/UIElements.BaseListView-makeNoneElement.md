---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-makeNoneElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-makeNoneElement.html"
source_sha256: 033dcbc84cc8c274ab95c43d07bd55bbba15e43a756a43797947cbdd7a43cb27
---

# [BaseListView](UIElements.BaseListView.md).makeNoneElement

## Declaration

```csharp
public Func<VisualElement> makeNoneElement;
```

### Description

This callback allows the user to set a Visual Element to replace the "List is empty" Label shown when the ListView is empty.

Setting this callback to anything other than `null` will remove the "List is empty" Label.
