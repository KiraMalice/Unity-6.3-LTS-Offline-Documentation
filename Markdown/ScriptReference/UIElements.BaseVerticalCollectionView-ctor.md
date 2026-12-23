---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseVerticalCollectionView-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseVerticalCollectionView-ctor.html"
source_sha256: 58d13472944a5183d3eae3d56e628e85867b0c38d0480698558bce0d2bab301e
---

# BaseVerticalCollectionView Constructor

## Declaration

```csharp
public BaseVerticalCollectionView();
```

### Description

Creates a [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md) with all default properties.
The [BaseVerticalCollectionView.itemsSource](UIElements.BaseVerticalCollectionView-itemsSource.md) must all be set for the BaseVerticalCollectionView to function properly.

---

## Declaration

```csharp
public BaseVerticalCollectionView(IList itemsSource,
float itemHeight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| itemsSource | The list of items to use as a data source. |
| itemHeight | The height of each item, in pixels. For `FixedHeight` virtualization only. |

### Description

Constructs a [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md), with all required properties provided.

---

## Declaration

```csharp
Obsolete 


public BaseVerticalCollectionView(IList itemsSource,
float itemHeight,
Func<VisualElement> makeItem,
Action<VisualElement,int> bindItem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| itemsSource | The list of items to use as a data source. |
| itemHeight | The height of each item, in pixels. For `FixedHeight` virtualization only. |
| makeItem | The factory method to call to create a display item. The method should return a VisualElement that can be bound to a data item. |
| bindItem | The method to call to bind a data item to a display item. The method receives as parameters the display item to bind, and the index of the data item to bind it to. |

### Description

Obsolete. Use [ListView](UIElements.ListView.md) or [TreeView](UIElements.TreeView.md) constructor directly.
