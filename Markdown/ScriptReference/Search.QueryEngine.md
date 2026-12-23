---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine.html"
source_sha256: ff44dd5955c8a8b5ce5a7bea9d46223ed052fa4284b78cfc5ac452cc005cd947
---

# QueryEngine

class in
UnityEditor.Search

/

Inherits from:[Search.QueryEngine\_1](Search.QueryEngine_1.md)

## Declaration

```csharp

```

### Description

A QueryEngine defines how to build a query from an input string.
It can be customized to support custom filters and operators.
Default query engine of type object.

See [QueryEngine<T>](Search.QueryEngine_1.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [QueryEngine](Search.QueryEngine-ctor.md) | Construct a new QueryEngine. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [globalStringComparison](Search.QueryEngine_1-globalStringComparison.md) | Global string comparison options for word matching and filter handling (if not overridden). |
| [searchDataCallback](Search.QueryEngine_1-searchDataCallback.md) | The callback used to get the data to match to the search words. |
| [searchDataOverridesStringComparison](Search.QueryEngine_1-searchDataOverridesStringComparison.md) | Indicates if word/phrase matching uses searchDataStringComparison or not. |
| [searchDataStringComparison](Search.QueryEngine_1-searchDataStringComparison.md) | String comparison options for word/phrase matching. |
| [searchWordMatcher](Search.QueryEngine_1-searchWordMatcher.md) | The function used to match the search data against the search words. |
| [skipIncompleteFilters](Search.QueryEngine_1-skipIncompleteFilters.md) | Boolean. Indicates if incomplete filters should be skipped. If true, filters are skipped. If false and validateFilters is true, incomplete filters will generate errors when parsed. |
| [skipUnknownFilters](Search.QueryEngine_1-skipUnknownFilters.md) | Boolean. Indicates if unknown filters should be skipped. If true, unknown filters are skipped. If false and validateFilters is true, unknown filters will generate errors if no default filter handler is provided. |
| [validateFilters](Search.QueryEngine_1-validateFilters.md) | Get or set if the engine must validate filters when parsing the query. Defaults to true. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddFilter](Search.QueryEngine_1.AddFilter.md) | Adds a new custom filter. |
| [AddFiltersFromAttribute](Search.QueryEngine_1.AddFiltersFromAttribute.md) | Adds all custom filters that are identified with the method attribute TFilterAttribute. |
| [AddNestedQueryAggregator](Search.QueryEngine_1.AddNestedQueryAggregator.md) | Adds a new nested query aggregator. An aggregator is an operation that can be applied on a nested query to aggregate the results of the nested query according to certain criteria. |
| [AddOperator](Search.QueryEngine_1.AddOperator.md) | Adds a custom filter operator. |
| [AddOperatorHandler](Search.QueryEngine_1.AddOperatorHandler.md) | Adds a custom filter operator handler. |
| [AddTypeParser](Search.QueryEngine_1.AddTypeParser.md) | Adds a type parser that parses a string and returns a custom type. Used by custom operator handlers (see AddOperatorHandler). |
| [ClearFilters](Search.QueryEngine_1.ClearFilters.md) | Removes all filters that were added on the QueryEngine. |
| [GetAllFilters](Search.QueryEngine_1.GetAllFilters.md) | Get all filters added on this QueryEngine. |
| [GetOperator](Search.QueryEngine_1.GetOperator.md) | Get a custom operator added on the QueryEngine. |
| [ParseQuery](Search.QueryEngine_1.ParseQuery.md) | Parses a query string into a ParsedQuery operation. This ParsedQuery operation can then be used to filter any data set of type TData. |
| [RemoveFilter](Search.QueryEngine_1.RemoveFilter.md) | Removes a custom filter. |
| [RemoveOperator](Search.QueryEngine_1.RemoveOperator.md) | Removes a custom operator that was added on the QueryEngine. |
| [SetDefaultFilter](Search.QueryEngine_1.SetDefaultFilter.md) | Sets the default filter handler for filters that were not registered. |
| [SetDefaultParamFilter](Search.QueryEngine_1.SetDefaultParamFilter.md) | Sets the default filter handler for function filters that were not registered. |
| [SetFilterNestedQueryTransformer](Search.QueryEngine_1.SetFilterNestedQueryTransformer.md) | Sets a filter's nested query transformer function. This function takes the result of a nested query and extracts the necessary data to compare with the filter. |
| [SetGlobalStringComparisonOptions](Search.QueryEngine_1.SetGlobalStringComparisonOptions.md) | Sets global string comparison options. Used for word matching and filter handling (unless overridden by filter). |
| [SetNestedQueryHandler](Search.QueryEngine_1.SetNestedQueryHandler.md) | Sets the function that will handle nested queries. Only one handler can be set. |
| [SetSearchDataCallback](Search.QueryEngine_1.SetSearchDataCallback.md) | Sets the callback used to fetch the data that is matched against the search words. |
| [SetSearchWordMatcher](Search.QueryEngine_1.SetSearchWordMatcher.md) | Set the search word matching function to be used instead of the default one. Set to null to use the default. |
| [TryGetFilter](Search.QueryEngine_1.TryGetFilter.md) | Get a filter by its token. |
