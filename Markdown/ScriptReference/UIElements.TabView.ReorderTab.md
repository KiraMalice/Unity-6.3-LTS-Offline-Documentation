---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TabView.ReorderTab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TabView.ReorderTab.html"
source_sha256: aae670ef8dad2fbceead7afa0a08f1f7b20c97b63d9549cfe626acb8c5e0f222
---

# [TabView](UIElements.TabView.md).ReorderTab

## Declaration

```csharp
public void ReorderTab(int from,
int to);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The current index of the tab to move. |
| to | The target index to move the tab to. |

### Description

Moves the tab from the specified index to a new index.

If the TabView contains a view-data-key, reorder the tab only after the view data is applied. Otherwise, the view data will override the order.
