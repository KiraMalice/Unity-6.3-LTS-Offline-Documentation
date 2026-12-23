---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchView.SetSearchText.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchView.SetSearchText.html"
source_sha256: f77a66f3f512a0c1c25d58619e3fb6fc92369dd0945b2888ee32b1e7afd259f0
---

# [ISearchView](Search.ISearchView.md).SetSearchText

## Declaration

```csharp
public void SetSearchText(string searchText,
Search.TextCursorPlacement moveCursor);
```

## Declaration

```csharp
public void SetSearchText(string searchText,
Search.TextCursorPlacement moveCursor,
int cursorInsertPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| searchText | Text displayed in the search view. |
| moveCursor | Position of the cursor after setting the search text. |

### Description

Sets the search query text.

![](../../StaticFiles/ScriptRefImages/Example_ISearchView_SetSearchText.png)
![](../../StaticFiles/ScriptRefImages/Example_ISearchView_SetSearchText_SetCursorPosition.png).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Search;

static class Example_ISearchView_SetSearchText
{
    [MenuItem("Examples/ISearchView/SetSearchText")]
    public static void SetInitialText()
    {
        var view = SearchService.ShowContextual("asset");

        // Set the initial text of Search view. By default the whole text of the search query will be selected.
        view.SetSearchText("t:prefab");
        Debug.Assert(view.context.searchText == "t:prefab");
    }

    [MenuItem("Examples/ISearchView/SetSearchText_WithCursorPosition")]
    public static void SetSearchText_WithCursorPosition()
    {
        var view = SearchService.ShowContextual("asset");
        view.SetSearchText("t:material", TextCursorPlacement.MoveLineStart);
    }

}
```
