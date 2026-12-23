---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchViewFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchViewFlags.html"
source_sha256: b73d0589d1a0ee13006046c66e0aff8ca95e3fecedf0b00acd0ad6407c28fc2d
---

# SearchViewFlags

enumeration

## Declaration

```csharp

```

### Description

Search view flags used to open the Object Picker in various states.

### Properties

| Property | Description |
| --- | --- |
| [None](Search.SearchViewFlags.None.md) | The Search Picker window will be opened using default options. |
| [Debug](Search.SearchViewFlags.Debug.md) | The Search Picker window reports debugging information while running queries. |
| [NoIndexing](Search.SearchViewFlags.NoIndexing.md) | The Search Picker window will ignore any indexed search entry while executing the search query. |
| [Packages](Search.SearchViewFlags.Packages.md) | The Search Picker window will include results from packages. |
| [OpenLeftSidePanel](Search.SearchViewFlags.OpenLeftSidePanel.md) | The Search Picker window will open with the Saved Searches panel open. |
| [OpenInspectorPreview](Search.SearchViewFlags.OpenInspectorPreview.md) | The Search Picker window will open with the Preview Inspector open. |
| [Centered](Search.SearchViewFlags.Centered.md) | The Object Picker window will open centered in the main Editor window. |
| [HideSearchBar](Search.SearchViewFlags.HideSearchBar.md) | The Search Picker window will hide the Search field. This means the user will not be able to edit the initial search query used to open the Search window. |
| [CompactView](Search.SearchViewFlags.CompactView.md) | The Object Picker window will open in compact list view. |
| [ListView](Search.SearchViewFlags.ListView.md) | The Search Picker window will open in list view. |
| [GridView](Search.SearchViewFlags.GridView.md) | The Search Picker window will open in grid view. |
| [TableView](Search.SearchViewFlags.TableView.md) | The Search Picker window will open in table view. |
| [EnableSearchQuery](Search.SearchViewFlags.EnableSearchQuery.md) | This flag enables the use of the Saved Searches workflow in the Search Picker window. |
| [DisableInspectorPreview](Search.SearchViewFlags.DisableInspectorPreview.md) | This flag disables the use of the Inspector Preview in the Search Picker window. |
| [DisableSavedSearchQuery](Search.SearchViewFlags.DisableSavedSearchQuery.md) | When creating a new search window, this flag can be used to disable the saved search query side panel. |
| [OpenInBuilderMode](Search.SearchViewFlags.OpenInBuilderMode.md) | This flag forces the picker to open in builder mode. |
| [OpenInTextMode](Search.SearchViewFlags.OpenInTextMode.md) | This flag forces the picker to open in text mode. |
| [DisableBuilderModeToggle](Search.SearchViewFlags.DisableBuilderModeToggle.md) | This flag disables the ability to switch between text mode and builder mode. |
| [Borderless](Search.SearchViewFlags.Borderless.md) | Opens a search window without any borders. This is useful to open the search window as a popup window for a quick pick. |
| [DisableQueryHelpers](Search.SearchViewFlags.DisableQueryHelpers.md) | No query helper page will show up if the search query text is empty and no result is yielded. |
| [DisableNoResultTips](Search.SearchViewFlags.DisableNoResultTips.md) | When no results are yielded by a query, do not display the no result tips page. |
| [IgnoreSavedSearches](Search.SearchViewFlags.IgnoreSavedSearches.md) | This flag ensure the previous search text from previous Search Window usage won't be restored. Thus the search window will always open with empty search text. |
| [ObjectPicker](Search.SearchViewFlags.ObjectPicker.md) | This flags tells that the search window needs to be shown as an Object Picker. By default we show the picker with a limited UI. |
| [ObjectPickerAdvancedUI](Search.SearchViewFlags.ObjectPickerAdvancedUI.md) | If the ObjectPicker flag is used, it tells the system to show the Object Picker Window using the full Search Window UI. |
