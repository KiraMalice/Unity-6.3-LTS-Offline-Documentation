---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchViewFlags.TableView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchViewFlags.TableView.html"
source_sha256: 5c97324fff1edc8c53cddaaf670fdd0d421a0fb771c834f6bda9665bcc406443
---

# [SearchViewFlags](Search.SearchViewFlags.md).TableView

## Declaration

```csharp

```

### Description

The Search Picker window will open in table view.

This can be useful if you want to use a search expression to display selected (that is using a select{} statement) values in a Search table.

```csharp
[SearchContext("select{p:t:material, @label, @size}", "expression;asset", SearchViewFlags.TableView)]
public Material selectMaterialBySize;
```
