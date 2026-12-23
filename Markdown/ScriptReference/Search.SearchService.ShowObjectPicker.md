---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.ShowObjectPicker.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.ShowObjectPicker.html"
source_sha256: a4e055ee47168f20c1e83be317167842b7242d8cc7e4b67ad8a5c6817fb5d7ce
---

# [SearchService](Search.SearchService.md).ShowObjectPicker

## Declaration

```csharp
public static Search.ISearchView ShowObjectPicker(Action<Object,bool> selectHandler,
Action<Object> trackingHandler,
string searchText,
string typeName,
Type filterType,
float defaultWidth,
float defaultHeight,
Search.SearchFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selectHandler | Callback to trigger when a user selects an item. |
| trackingHandler | Callback to trigger when the user is modifying a Search selection (i.e. tracking the currently selected item). |
| searchText | Initial search text. |
| typeName | Type name of the object to select. Can be used to replace filterType. |
| filterType | Type of the object to select. |
| defaultWidth | Initial width of the window. |
| defaultHeight | Initial height of the window. |
| flags | Options defining how the query is performed. |

### Returns

**ISearchView**
Returns the search view window instance.

### Description

Open a Search Picker window for Unity objects.

Use Search as an object picker to select any Unity object based on the specified filter type. For a more generic picker, please use [SearchService.ShowPicker](Search.SearchService.ShowPicker.md).
