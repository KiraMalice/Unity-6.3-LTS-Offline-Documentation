---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchProposition-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchProposition-ctor.html"
source_sha256: 36c0c3c3f9ba002c7c67f8eff9a844261a146d1347422190fcee844fe4cc6360
---

# SearchProposition Constructor

## Declaration

```csharp
public SearchProposition(string label,
string replacement,
string help,
int priority,
Texture2D icon,
object data,
Color color);
```

## Declaration

```csharp
public SearchProposition(string category,
string label,
string replacement,
string help,
int priority,
Search.TextCursorPlacement moveCursor,
Texture2D icon,
Type type,
object data,
Color color);
```

## Declaration

```csharp
public SearchProposition(string label,
string replacement,
string help,
int priority,
Search.TextCursorPlacement moveCursor,
Texture2D icon,
Color color);
```

### Parameters

| Parameter | Description |
| --- | --- |
| category | Category text used to group propositions together in query builder mode. |
| label | Display text of the proposition. |
| replacement | Text used to auto-complete the query when selected. |
| help | Help text used to display additional information about the search proposition. |
| priority | Value used to sort the propositions among other search propositions when displaying choices to the user. |
| moveCursor | Indicates when the text cursor should be moved when auto-completing the query with the selected proposition. |
| icon | Icon used to display the proposition. |
| color | Color used in query builder mode to draw the block using a specific color. |
| data | User data that the user can retrieve later to determine the nature of the proposition. |
| type | Type of search proposition value. This information is used in the query builder mode. |

### Description

Create a new search proposition.

Used with [SearchProvider.fetchPropositions](Search.SearchProvider-fetchPropositions.md).
