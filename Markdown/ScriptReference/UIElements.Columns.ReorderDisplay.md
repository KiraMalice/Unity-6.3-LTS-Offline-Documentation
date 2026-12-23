---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Columns.ReorderDisplay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Columns.ReorderDisplay.html"
source_sha256: c721b2029c9b4235d0384675a7bbb1a5dd3ad19cc539ae760da74e44ca537b07
---

# [Columns](UIElements.Columns.md).ReorderDisplay

## Declaration

```csharp
public void ReorderDisplay(int from,
int to);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The display index of the column to move. |
| to | The display index where the column will be moved to. |

### Description

Reorders the display of a column at the specified source index, to the destination index.

This does not change the order in the original columns data, only in columns being displayed.
