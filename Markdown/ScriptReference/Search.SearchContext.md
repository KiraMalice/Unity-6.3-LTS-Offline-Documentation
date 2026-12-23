---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchContext.html"
source_sha256: e6b98448a828f1af66a2558dfd9b3ef149e4e198b6d258b7f096d06577fb291a
---

# SearchContext

class in
UnityEditor.Search

  

Implements interfaces:[ISerializationCallbackReceiver](ISerializationCallbackReceiver.md)

## Declaration

```csharp

```

### Description

The search context includes all the data necessary to perform a query. It allows the full customization of how a query may be performed.

### Properties

| Property | Description |
| --- | --- |
| [empty](Search.SearchContext-empty.md) | Indicates of the search query is empty. This exclude the search filter id. In example if the search text is h: , then this property will still return true. |
| [filterId](Search.SearchContext-filterId.md) | Explicit filter ID. Usually it is the first search token like h:, p: to do an explicit search for a given search provider. Can be null. |
| [options](Search.SearchContext-options.md) | Search context options. |
| [progressId](Search.SearchContext-progressId.md) | Progress handle to display the progress bar for the search currently in progress. |
| [providers](Search.SearchContext-providers.md) | Which search providers are active for this particular context. |
| [searchInProgress](Search.SearchContext-searchInProgress.md) | Indicates if an asynchronous search is currently in progress for this context. |
| [searchPhrase](Search.SearchContext-searchPhrase.md) | Returns a phrase that contains only words separated by spaces. |
| [searchQuery](Search.SearchContext-searchQuery.md) | Processed search query (no filterId, no textFilters). |
| [searchQueryOffset](Search.SearchContext-searchQueryOffset.md) | Character offset of the processed search query in the raw search text. |
| [searchText](Search.SearchContext-searchText.md) | Raw search text (what is in the Search text box). |
| [searchView](Search.SearchContext-searchView.md) | The search view presenting the search results. |
| [searchWords](Search.SearchContext-searchWords.md) | Search query tokenized by words. All text filters are discarded and all words are in lowercase. |
| [selection](Search.SearchContext-selection.md) | Returns the search result selection if any. |
| [textFilters](Search.SearchContext-textFilters.md) | All tokens containing a colon (':'). |
| [wantsMore](Search.SearchContext-wantsMore.md) | Indicates if the search should return all the results instead of only the most relevant. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchContext](Search.SearchContext-ctor.md) | Creates a new search context. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSearchQueryError](Search.SearchContext.AddSearchQueryError.md) | Adds a new query error on this context. |
| [AddSearchQueryErrors](Search.SearchContext.AddSearchQueryErrors.md) | Adds new query errors on this context. |
| [Dispose](Search.SearchContext.Dispose.md) | Dispose of the Search Context. |
| [IsEnabled](Search.SearchContext.IsEnabled.md) | Checks if a search provider is available to process a query. |
| [SetFilter](Search.SearchContext.SetFilter.md) | Enables or disables a single search provider. A disabled search provider won't be asked to provide items to resolve the query. |

### Events

| Event | Description |
| --- | --- |
| [asyncItemReceived](Search.SearchContext-asyncItemReceived.md) | This event is used to receive any asynchronous search result. |
| [sessionEnded](Search.SearchContext-sessionEnded.md) | Invoked when a Search has ended. |
| [sessionStarted](Search.SearchContext-sessionStarted.md) | Invoked when a Search is started. |
