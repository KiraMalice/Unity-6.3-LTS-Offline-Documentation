---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView-ctor.html"
source_sha256: dfcc4840f5430c47e083b9c6511432383e3e1170a7d4414283d5c46e3758e29d
---

# BaseListView Constructor

## Declaration

```csharp
public BaseListView();
```

### Description

Creates a [BaseListView](UIElements.BaseListView.md) with all default properties. The [BaseVerticalCollectionView.itemsSource](UIElements.BaseVerticalCollectionView-itemsSource.md)
must all be set for the BaseListView to function properly.

---

## Declaration

```csharp
public BaseListView(IList itemsSource,
float itemHeight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| itemsSource | The list of items to use as a data source. |
| itemHeight | The height of each item, in pixels. |

### Description

Constructs a [BaseListView](UIElements.BaseListView.md), with all important properties provided.
