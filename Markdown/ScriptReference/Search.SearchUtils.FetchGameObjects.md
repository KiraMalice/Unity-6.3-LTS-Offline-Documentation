---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.FetchGameObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.FetchGameObjects.html"
source_sha256: 5efc66bd800076172623b106b66e3adabcc3a634901538caacb6a7fe635955fe
---

# [SearchUtils](Search.SearchUtils.md).FetchGameObjects

## Declaration

```csharp
public static GameObject[] FetchGameObjects(SceneManagement.Scene scene);
```

## Declaration

```csharp
public static IEnumerable<GameObject> FetchGameObjects();
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene to get objects from. |

### Returns

**GameObject[]**
The array of game objects in the scene.

### Description

Utility function to fetch all the game objects in a particular scene.

Use `SearchUtils.FetchGameObjects` to create a custom [SearchProvider](Search.SearchProvider.md) that is able to access current scene objects.

```csharp
static void OnEnable()
{
    s_GameObjects = SearchUtils.FetchGameObjects().ToArray();
    s_QueryEngine = new QueryEngine<GameObject>();

    // Id supports all operators
    s_QueryEngine.AddFilter("id", go => go.GetInstanceID());
    // Name supports only :, = and !=
    s_QueryEngine.AddFilter("n", go => go.name, new[] {":", "=", "!="});

    // Add distance filtering. Does not support :.
    s_QueryEngine.AddFilter("dist", DistanceHandler, DistanceParamHandler, new[] {"=", "!=", "<", ">", "<=", ">="});
}
```

```csharp
static IEnumerator SearchItems(SearchContext context, SearchProvider provider)
{
    var query = s_QueryEngine.ParseQuery(context.searchQuery);
    if (!query.valid)
        yield break;

    var filteredObjects = query.Apply(s_GameObjects);
    foreach (var filteredObject in filteredObjects)
    {
        yield return provider.CreateItem(filteredObject.GetInstanceID().ToString(), null, null, null, filteredObject.GetInstanceID());
    }
}
```
