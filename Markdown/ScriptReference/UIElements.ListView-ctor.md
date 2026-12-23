---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ListView-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ListView-ctor.html"
source_sha256: e9d5e9e4e625751b21883626d837507f2bee4d506e6e114aa4682f2633886370
---

# ListView Constructor

## Declaration

```csharp
public ListView();
```

### Description

Creates a [ListView](UIElements.ListView.md) with all default properties. The ListView.itemsSource
must all be set for the ListView to function properly.

---

## Declaration

```csharp
public ListView(IList itemsSource,
float itemHeight,
Func<VisualElement> makeItem,
Action<VisualElement,int> bindItem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| itemsSource | The list of items to use as a data source. |
| itemHeight | The height of each item, in pixels. |
| makeItem | The factory method to call to create a display item. The method should return a VisualElement that can be bound to a data item. |
| bindItem | The method to call to bind a data item to a display item. The method receives as parameters the display item to bind, and the index of the data item to bind it to. |

### Description

Constructs a [ListView](UIElements.ListView.md), with all important properties provided.
