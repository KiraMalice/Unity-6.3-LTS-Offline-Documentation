---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchView.html"
source_sha256: d274512e98bf682c2c35aa9706167686890513402e2bb23f734a236a8e172158
---

# ISearchView

interface in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Search view interface used by the search context to execute UI operations.

### Properties

| Property | Description |
| --- | --- |
| [context](Search.ISearchView-context.md) | Returns the current view search context. |
| [currentGroup](Search.ISearchView-currentGroup.md) | Indicates the current group that is selected by the user. |
| [displayMode](Search.ISearchView-displayMode.md) | Indicates how the data is displayed in the UI. |
| [filterCallback](Search.ISearchView-filterCallback.md) | Callback used to filter items shown in the list. |
| [itemIconSize](Search.ISearchView-itemIconSize.md) | Defines the size of items in the search view. |
| [multiselect](Search.ISearchView-multiselect.md) | Allows multi-selection of items in the list/grid of items. If false, a user can only select a single item. |
| [position](Search.ISearchView-position.md) | Returns the absolute position of the Search window. |
| [results](Search.ISearchView-results.md) | Returns the list of all search results. |
| [searchInProgress](Search.ISearchView-searchInProgress.md) | Indicates that the search view is currently running a query and it has not yet completed. |
| [selectCallback](Search.ISearchView-selectCallback.md) | Callback used to override a default Search behavior. |
| [selection](Search.ISearchView-selection.md) | Returns the selected items in the view. |
| [state](Search.ISearchView-state.md) | Returns the view model state of the Search Window. |
| [trackingCallback](Search.ISearchView-trackingCallback.md) | Callback used to override the tracking behavior. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSelection](Search.ISearchView.AddSelection.md) | Adds new items to the current selection. |
| [Close](Search.ISearchView.Close.md) | Closes the search view. |
| [ExecuteAction](Search.ISearchView.ExecuteAction.md) | Executes a Search action on a given list of items. |
| [ExecuteSelection](Search.ISearchView.ExecuteSelection.md) | Execute the default action of the active selection. |
| [Focus](Search.ISearchView.Focus.md) | Make sure the Search window is now selected to receive input from a user. |
| [FocusSearch](Search.ISearchView.FocusSearch.md) | Focus the search text field control. |
| [IsPicker](Search.ISearchView.IsPicker.md) | Indicates if the search view is being used as an advanced search picker. |
| [Refresh](Search.ISearchView.Refresh.md) | Triggers a refresh of the search view and refetches all the search items from enabled search providers. |
| [Repaint](Search.ISearchView.Repaint.md) | Requests the search view to repaint itself. |
| [SelectSearch](Search.ISearchView.SelectSearch.md) | Puts focus in the SearchView text field AND selects all the text inside the text field (if any). |
| [SetColumns](Search.ISearchView.SetColumns.md) | Sets the search view property table columns. |
| [SetSearchText](Search.ISearchView.SetSearchText.md) | Sets the search query text. |
| [SetSelection](Search.ISearchView.SetSelection.md) | Updates the search view with a new selection. |
| [ShowItemContextualMenu](Search.ISearchView.ShowItemContextualMenu.md) | Shows a contextual menu for the specified item. |
