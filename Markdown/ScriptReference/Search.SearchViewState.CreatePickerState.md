---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchViewState.CreatePickerState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchViewState.CreatePickerState.html"
source_sha256: c82425899388b54eeed1fee6721bfeabdbebbd4be12cc84b1531e25343719fe5
---

# [SearchViewState](Search.SearchViewState.md).CreatePickerState

## Declaration

```csharp
public static Search.SearchViewState CreatePickerState(string title,
Search.SearchContext context,
Action<Object,bool> selectObjectHandler,
Action<Object> trackingObjectHandler,
string typeName,
Type filterType,
Search.SearchViewFlags flags);
```

## Declaration

```csharp
public static Search.SearchViewState CreatePickerState(string title,
Search.SearchContext context,
Action<SearchItem,bool> selectHandler,
Action<SearchItem> trackingHandler,
Func<SearchItem,bool> filterHandler,
Search.SearchViewFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| title | Title of the picker window. |
| context | SearchContext used to setup whcih SearchProvider and initial query are setup for this Picker. |
| selectObjectHandler | Selector Callback. |
| trackingObjectHandler | Callbacks triggeeds when the select selects an item. |
| typeName | Name of the type of assets or components we want to pick. |
| filterType | Type of the items we want to pick. |
| flags | Flags specifying how the picker view should be displayed. |
| selectHandler | Selector Callback. |
| trackingHandler | Callbacks triggeeds when the select selects an item. |
| filterHandler | Filtering calback. |

### Returns

**SearchViewState**
Returns a view state use to open an Object picker.

### Description

Create a SearchViewState specially setup to show an Object Picker.
