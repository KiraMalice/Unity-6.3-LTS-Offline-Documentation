---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchAction-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchAction-ctor.html"
source_sha256: 46b53e8a5d7f7f3f3156c98eb17f063d4a3ea8ec7d07b68ee0ee8c8cfef50c69
---

# SearchAction Constructor

## Declaration

```csharp
public SearchAction(string providerId,
string id,
GUIContent content);
```

## Declaration

```csharp
public SearchAction(string providerId,
string id,
GUIContent content,
Action<SearchItem[]> handler);
```

## Declaration

```csharp
public SearchAction(string providerId,
string id,
GUIContent content,
Action<SearchItem> handler);
```

## Declaration

```csharp
public SearchAction(string providerId,
string name,
Texture2D icon,
string tooltip,
Action<SearchItem[]> handler);
```

## Declaration

```csharp
public SearchAction(string providerId,
string name,
Texture2D icon,
string tooltip,
Action<SearchItem> handler);
```

## Declaration

```csharp
public SearchAction(string providerId,
string name,
Texture2D icon,
string tooltip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Unique action id used to find it back later. |
| providerId | The search provider ID that supports this action. |
| content | Displays the displayname, an icon, and a tooltip when displaying the action in the Action Menu. |
| handler | Handler that executes the action. |
| name | Label name when displaying the action in the Action Menu. |
| icon | Icon for the action in the Action Menu. |
| tooltip | Tooltip associated with the action when displayed in the Action Menu. |

### Description

Default constructor to build a search action.
