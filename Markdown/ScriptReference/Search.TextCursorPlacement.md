---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.TextCursorPlacement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.TextCursorPlacement.html"
source_sha256: a6441f024fe9282fd581c8da07d5f57d92b317f7ec7b56477e82ae3263b9601f
---

# TextCursorPlacement

enumeration

## Declaration

```csharp

```

### Description

Where to place the cursor in the text. (see [ISearchView.SetSearchText](Search.ISearchView.SetSearchText.md)).

```csharp
[MenuItem("Examples/ISearchView/SetSearchText_WithCursorPosition")]
public static void SetSearchText_WithCursorPosition()
{
    var view = SearchService.ShowContextual("asset");
    view.SetSearchText("t:material", TextCursorPlacement.MoveLineStart);
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](Search.TextCursorPlacement.None.md) | Do not move the cursor. |
| [MoveLineEnd](Search.TextCursorPlacement.MoveLineEnd.md) | Move the cursor to the end of the line of text. |
| [MoveLineStart](Search.TextCursorPlacement.MoveLineStart.md) | Move the cursor to the beginning of the line of text. |
| [MoveToEndOfPreviousWord](Search.TextCursorPlacement.MoveToEndOfPreviousWord.md) | Move the cursor to the end of the previous word. |
| [MoveToStartOfNextWord](Search.TextCursorPlacement.MoveToStartOfNextWord.md) | Move the cursor to the start of the previous word. |
| [MoveWordLeft](Search.TextCursorPlacement.MoveWordLeft.md) | Move the cursor one word to the left. |
| [MoveWordRight](Search.TextCursorPlacement.MoveWordRight.md) | Move the cursor one word to the right. |
| [MoveAutoComplete](Search.TextCursorPlacement.MoveAutoComplete.md) | Default cursor position (end of the line of text). |
| [Default](Search.TextCursorPlacement.Default.md) | Do not move the cursor. |
