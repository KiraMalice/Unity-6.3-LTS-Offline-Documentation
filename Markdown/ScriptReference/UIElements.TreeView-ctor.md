---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TreeView-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TreeView-ctor.html"
source_sha256: d8e472e540a47202f47d7d5a4653aa5468a5f3b677eba60febd5d305c877eae4
---

# TreeView Constructor

## Declaration

```csharp
public TreeView();
```

### Description

Creates a [TreeView](UIElements.TreeView.md) with all default properties.

Use BaseTreeView.SetRootItems\_1 to add content.

---

## Declaration

```csharp
public TreeView(Func<VisualElement> makeItem,
Action<VisualElement,int> bindItem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| makeItem | The factory method to call to create a display item. The method should return a VisualElement that can be bound to a data item. |
| bindItem | The method to call to bind a data item to a display item. The method receives as parameters the display item to bind, and the index of the data item to bind it to. |

### Description

Creates a [TreeView](UIElements.TreeView.md) with specified factory methods.

Use BaseTreeView.SetRootItems\_1 to add content.

---

## Declaration

```csharp
public TreeView(int itemHeight,
Func<VisualElement> makeItem,
Action<VisualElement,int> bindItem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| itemHeight | The item height to use in FixedHeight virtualization mode. |
| makeItem | The factory method to call to create a display item. The method should return a VisualElement that can be bound to a data item. |
| bindItem | The method to call to bind a data item to a display item. The method receives as parameters the display item to bind, and the index of the data item to bind it to. |

### Description

Creates a [TreeView](UIElements.TreeView.md) with specified factory methods using the fixed height virtualization method.

Use BaseTreeView.SetRootItems\_1 to add content.
