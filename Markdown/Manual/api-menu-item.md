---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/api-menu-item.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/api-menu-item.html"
source_sha256: d9d4be759e45b29b7a9b0dcd84dd0ded887a6c65aa49c839505fa9f89541b45b
---

# Invoke from the main menu

To create a custom menu item that invokes a search, use the `MenuItem` attribute. The following example creates a menu item that searches the Asset Store for free assets:

```
[MenuItem("Search/Free Asset Gifts")]
static void SearchStore()
{
    var storeContext = SearchService.CreateContext("store", "price=0");
    var viewState = new SearchViewState(storeContext,
        UnityEngine.Search.SearchViewFlags.DisableNoResultTips |
        UnityEngine.Search.SearchViewFlags.GridView);
    viewState.windowTitle = new GUIContent("Free Stuff for Christmas");
    viewState.queryBuilderEnabled = true;
    SearchService.ShowWindow(viewState);
}
```
