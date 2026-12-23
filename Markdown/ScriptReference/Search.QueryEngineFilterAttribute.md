---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngineFilterAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngineFilterAttribute.html"
source_sha256: 9b22007c2cc09fa179620b7d497bb18f1c1b2c295b7333d326d5d8e20d004014
---

# QueryEngineFilterAttribute

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Base attribute class used to define a custom filter on a QueryEngine.
All filter types supported by QueryEngine.AddFilter are supported by this attribute.

For a usage example, see [QueryEngine.AddFiltersFromAttribute](Search.QueryEngine_1.AddFiltersFromAttribute.md).

### Properties

| Property | Description |
| --- | --- |
| [comparisonOptions](Search.QueryEngineFilterAttribute-comparisonOptions.md) | String comparison options. |
| [overridesStringComparison](Search.QueryEngineFilterAttribute-overridesStringComparison.md) | Flag indicating if the filter overrides the global string comparison options. Set to true when the comparisonOptions are used. |
| [paramTransformerFunction](Search.QueryEngineFilterAttribute-paramTransformerFunction.md) | Name of the parameter transformer function to use with this filter. Tag the parameter transformer function with the appropriate ParameterTransformer attribute. |
| [supportedOperators](Search.QueryEngineFilterAttribute-supportedOperators.md) | List of supported operator tokens. Null for all operators. |
| [token](Search.QueryEngineFilterAttribute-token.md) | The identifier of the filter. Typically what precedes the operator in a filter (i.e. "id" in "id>=2"). |
| [useParamTransformer](Search.QueryEngineFilterAttribute-useParamTransformer.md) | Flag indicating if this filter uses a parameter transformer function. Set to true when paramTransformerFunction is used. |
| [useRegularExpressionToken](Search.QueryEngineFilterAttribute-useRegularExpressionToken.md) | Indicates if the filter uses a regular expression token or not. |

### Constructors

| Constructor | Description |
| --- | --- |
| [QueryEngineFilterAttribute](Search.QueryEngineFilterAttribute-ctor.md) | Create a filter with the corresponding token and supported operators. |
