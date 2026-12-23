---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchTable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchTable.html"
source_sha256: 441c0d5894ae06402baeaa72b53ea89ae1228b39034cabd2c71c10d3ba80403e
---

# SearchTable

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

A search table configuration is used to define the columns when search results are displayed in table view.

See [DisplayMode.Table](Search.DisplayMode.Table.md).

```csharp
static SearchTable CreateDecalsTableConfiguration()
{
    var materialIcon = EditorGUIUtility.Load("Material Icon") as Texture;
    var shaderIcon = EditorGUIUtility.Load("Shader Icon") as Texture;
    return new SearchTable("decals", new SearchColumn[]
    {
        new SearchColumn("DecalsName0", "label", "name", new GUIContent("Name", materialIcon)) { width = 160 },
        new SearchColumn("DecalsShader1", "#shader", "name", new GUIContent("Shader", shaderIcon)) { width = 150 },
        new SearchColumn("DecalsBaseColor1", "#_BaseColor", "color", new GUIContent("Color", shaderIcon)) { width = 130 },
    });
}
```

The previous example can be used when creating a [SearchViewState](Search.SearchViewState.md).

```csharp
var selectHandler = args.selectorClosedHandler;
var trackingHandler = args.trackingHandler;

var query = SearchService.CreateContext(CreateDecalProvider(), $"a={dbName} t={selectContext.requiredTypeNames.First()} shader=Decal");
var viewState = SearchViewState.CreatePickerState("decals",
    query,
    selectHandler: (item, canceled) => selectHandler(item?.ToObject(), canceled),
    trackingHandler: (item) => trackingHandler(item?.ToObject()), null,
    SearchViewFlags.TableView
    );
viewState.tableConfig = CreateDecalsTableConfiguration();
var materialIcon = EditorGUIUtility.Load("Material Icon") as Texture;
viewState.windowTitle = new GUIContent("Material Decals", materialIcon);
viewState.hideAllGroup = true;
viewState.position = SearchUtils.GetMainWindowCenteredPosition(new Vector2(600, 400));
s_SearchView = SearchService.ShowPicker(viewState);
```

### Properties

| Property | Description |
| --- | --- |
| [columns](Search.SearchTable-columns.md) | Search columns displayed in table view. |
| [id](Search.SearchTable-id.md) | Unique id of the search table used for persistance. |
| [itemHeight](Search.SearchTable-itemHeight.md) | Setup the fixed height of all items in the table. |
| [name](Search.SearchTable-name.md) | Display name of the search table used for serialization. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchTable](Search.SearchTable-ctor.md) | Creates a new search table configuration. |

### Public Methods

| Method | Description |
| --- | --- |
| [Assign](Search.SearchTable.Assign.md) | Assign from a SeachTable. Will copy (and clone) every member from the source SearchTable. |
| [Clone](Search.SearchTable.Clone.md) | Creates a copy of the search table configuration. |
| [InitFunctors](Search.SearchTable.InitFunctors.md) | Initialize all search columns functors based on their format provider. |

### Static Methods

| Method | Description |
| --- | --- |
| [LoadFromFile](Search.SearchTable.LoadFromFile.md) | Load a search table configuraiton from a JSON file. |
