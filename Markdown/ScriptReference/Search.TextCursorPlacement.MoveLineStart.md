---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.TextCursorPlacement.MoveLineStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.TextCursorPlacement.MoveLineStart.html"
source_sha256: ca658caa2e6e11cde59881fc5fe8f7df450bfb5e05e6b70d391995687c757378
---

# [TextCursorPlacement](Search.TextCursorPlacement.md).MoveLineStart

## Declaration

```csharp

```

### Description

Move the cursor to the beginning of the line of text.

```csharp
[MenuItem("Examples/ISearchView/SetSearchText_WithCursorPosition")]
public static void SetSearchText_WithCursorPosition()
{
    var view = SearchService.ShowContextual("asset");
    view.SetSearchText("t:material", TextCursorPlacement.MoveLineStart);
}
```
