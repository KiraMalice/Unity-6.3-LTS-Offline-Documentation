---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/search-calculator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/search-calculator.html"
source_sha256: 96d61c780befcb1514758a4c04190064bc33d4e7e2c30a7b79401674f8db5aa3
---

# The calculator

The Calculator search provider performs mathematical calculations that you can copy to the clipboard. You can also save the formula as a reusable search query, so it’s available to anyone in the project.

For more information about mathematical expressions, refer to [Use numeric field expressions](InspectorNumericFields.md).

**Note:** You can’t implicitly use this search provider [as part of a default search](search-filter-by-provider.md). You must explicitly use its search token or its [visual query](search-visual-query.md) filter.

## Query syntax

Provider token: `=`

**Tip:** If you leave only the Calculator search provider [active](search-manage-providers.md), you don’t have to use the provider token.

Supported operators: `+ - * / % ^ ( )`

Query examples:

- `=cos(3 * (2 * pi) * 5)`
- `=42/34 + (56 % 6)`
- `=23 * 9 ^ 3`

## Provider filters

The Calculator search provider doesn’t have any filters.

## Results

**Search** window tab: **Calculator**.

## Actions

To copy the result to the clipboard, double-click it, or right-click and select **Exec**.

## Additional resources

- [Visual query builder reference](search-visual-query.md)
- [Textual query references](search-textual-query.md)
- [Activate and deactivate search providers](search-manage-providers.md)
- [Search query operators](search-query-operators.md)
- [Use numeric field expressions](InspectorNumericFields.md)
